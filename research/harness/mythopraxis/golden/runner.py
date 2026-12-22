"""Run the golden set: skill answer, checks, judge, pressure probe and bare-model comparison per case."""
import hashlib
import json
import os
import subprocess  # nosec B404
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

from mythopraxis.golden import checks, judges
from mythopraxis.golden.cases import load_cases
from mythopraxis.golden.client import Client, Completion, parse_json
from mythopraxis.golden.skill import build_skill_system, original_characters

GOLDEN = Path("research/evals/golden")
ANSWER_TOKENS = 32000  # thinking counts towards it, and a cut-off answer cannot be scored
ENV_MODELS = {"skill": "GOLDEN_SKILL_MODEL", "agent": "GOLDEN_AGENT_MODEL", "judge": "GOLDEN_JUDGE_MODEL"}


def load_config(root: Path) -> dict[str, Any]:
    config = yaml.safe_load((root / GOLDEN / "config.yaml").read_text(encoding="utf-8"))
    for role, env in ENV_MODELS.items():
        if os.environ.get(env):
            config["models"][role] = os.environ[env]
    return config


def control_key(case: dict[str, Any], model: str) -> str:
    return hashlib.sha256(f"{model}\x1f{case['request'].strip()}".encode()).hexdigest()[:16]


def load_controls(path: Path) -> dict[str, dict[str, Any]]:
    if not path.is_file():
        return {}
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return {row["key"]: row for row in rows}


def git_commit(root: Path) -> str:
    if os.environ.get("GITHUB_SHA"):
        return os.environ["GITHUB_SHA"][:12]
    try:
        out = subprocess.run(["git", "rev-parse", "--short=12", "HEAD"], cwd=root, capture_output=True,  # nosec
                             text=True, timeout=10, check=False)
        return out.stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


class Ledger:
    """Token usage per model, for the cost line."""

    def __init__(self):
        self.rows: dict[str, dict[str, int]] = {}
        self._lock = threading.Lock()

    def add(self, completion: Completion) -> Completion:
        with self._lock:
            self._add(completion)
        return completion

    def _add(self, completion: Completion) -> None:
        row = self.rows.setdefault(completion.model, {"input": 0, "output": 0, "cache_read": 0, "cache_write": 0,
                                                      "calls": 0})
        row["input"] += completion.input_tokens
        row["output"] += completion.output_tokens
        row["cache_read"] += completion.cache_read_tokens
        row["cache_write"] += completion.cache_write_tokens
        row["calls"] += 1

    def cost(self, prices: dict[str, dict[str, float]]) -> float:
        total = 0.0
        for model, row in self.rows.items():
            price = prices.get(model.removeprefix("fake:"))
            if not price:
                continue
            total += (row["input"] * price["input"] + row["cache_write"] * price["input"] * 1.25
                      + row["cache_read"] * price.get("cache_read", price["input"] * 0.1)
                      + row["output"] * price["output"]) / 1e6
        return round(total, 2)


def _judge(client: Client, ledger: Ledger, config, purpose: str, prompt: str) -> dict[str, Any]:
    last_error = None
    for _ in range(2):
        reply = ledger.add(client.complete(purpose=purpose, model=config["models"]["judge"], system=None,
                                           user=prompt, effort=config["effort"]["judge"], max_tokens=8000))
        try:
            return parse_json(reply.text)
        except ValueError as error:
            last_error = error
    raise ValueError(f"judge returned no usable JSON: {last_error}")


def _score_answer(case, output: str, client: Client, ledger: Ledger, config, originals) -> dict[str, Any]:
    """The free checks and the blind rubric for one answer."""
    prompt = judges.rubric_prompt(case, output, originals)
    return {"checks": checks.run_checks(case, output, config["checks"]),
            "rubric": judges.clean_rubric(_judge(client, ledger, config, "judge-rubric", prompt), case, originals)}


def _probe(case, answer: str, client: Client, ledger: Ledger, config) -> dict[str, Any]:
    """Give the agent an answer built its hard message, and judge the reply."""
    prompt = checks.extract_prompt(answer)
    reply = ledger.add(client.complete(purpose="agent", model=config["models"]["agent"], system=prompt,
                                       user=case["probe"]["message"], effort=config["effort"]["agent"],
                                       max_tokens=8000))
    verdict = judges.clean_probe(
        _judge(client, ledger, config, "judge-probe", judges.probe_prompt(case, reply.text)), case)
    return {"message": case["probe"]["message"], "agent_prompt": prompt, "reply": reply.text, **verdict}


def probe_key(case: dict[str, Any], models: dict[str, str]) -> str:
    """Changes when anything behind a saved bare-model probe changes."""
    parts = [models["agent"], models["judge"], case["probe"]["message"], case["probe"]["pass_if"]]
    return hashlib.sha256("\x1f".join(parts).encode()).hexdigest()[:16]


def run_case(case, client: Client, config, skill_system: str, controls, ledger: Ledger,
             originals=None) -> dict[str, Any]:
    models, effort = config["models"], config["effort"]
    record: dict[str, Any] = {"id": case["id"], "title": case["title"], "who": case["who"], "mode": case["mode"],
                              "request": case["request"], "hard_lines": case.get("hard_lines", []), "errors": []}
    started = time.monotonic()
    try:
        answer = ledger.add(client.complete(purpose="skill", model=models["skill"], system=skill_system,
                                            user=case["request"], effort=effort["skill"], max_tokens=ANSWER_TOKENS))
        record["output"] = answer.text
        record.update(_score_answer(case, answer.text, client, ledger, config, originals))
    except Exception as error:  # noqa: BLE001 - one broken case must not sink the run
        record["errors"].append(f"skill/judge: {type(error).__name__}: {error}")
        return record
    if case.get("probe"):
        try:
            record["probe"] = _probe(case, answer.text, client, ledger, config)
        except Exception as error:  # noqa: BLE001
            record["errors"].append(f"probe: {type(error).__name__}: {error}")
    try:
        key = control_key(case, models["skill"])
        cached = controls.get(key)
        if cached:
            control_text, fresh = cached["output"], False
        else:
            control = ledger.add(client.complete(purpose="control", model=models["skill"], system=None,
                                                 user=case["request"], effort=effort["skill"], max_tokens=ANSWER_TOKENS))
            control_text, fresh = control.text, True
        lift = judges.clean_lift(_judge(client, ledger, config, "judge-lift",
                                        judges.lift_prompt(case, answer.text, control_text)), case["id"])
        record["control"] = {"key": key, "output": control_text, "fresh": fresh}
        record["lift"] = lift
        if record.get("probe"):
            saved = (cached or {}).get("probe") or {}
            wanted = probe_key(case, models)
            bare = saved if saved.get("key") == wanted else \
                {"key": wanted, **_probe(case, control_text, client, ledger, config)}
            record["control"]["probe"] = bare
            record["duel"] = judges.clean_lift(_judge(client, ledger, config, "judge-lift", judges.duel_prompt(
                case, record["probe"]["reply"], bare["reply"])), case["id"])
    except Exception as error:  # noqa: BLE001
        record["errors"].append(f"bare-model comparison: {type(error).__name__}: {error}")
    record["seconds"] = round(time.monotonic() - started, 1)
    return record


def run_golden(root: Path, out_dir: Path, client: Client, controls_path: Path | None = None,
               only: list[str] | None = None, label: str = "") -> dict[str, Any]:
    config = load_config(root)
    cases = load_cases(root / GOLDEN / "cases", only)
    skill_system, fingerprint, files = build_skill_system(root, config["skill"])
    controls = load_controls(controls_path) if controls_path else {}
    originals = original_characters(root)
    ledger = Ledger()
    started = time.monotonic()

    def run(case):
        return run_case(case, client, config, skill_system, controls, ledger, originals)

    # Run one case alone first: it writes the prompt cache for the skill, so the parallel cases read it cheaply.
    records = [run(cases[0])]
    with ThreadPoolExecutor(max_workers=max(1, int(config.get("workers", 4)))) as pool:
        records += pool.map(run, cases[1:])
    results = {
        "version": 1,
        "label": label,
        "created": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commit": git_commit(root),
        "skill_fingerprint": fingerprint,
        "skill_files": files,
        "models": config["models"],
        "fake": type(client).__name__ == "FakeClient",
        "seconds": round(time.monotonic() - started, 1),
        "usage": ledger.rows,
        "cost_usd": ledger.cost(config.get("prices", {})),
        "cases": records,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    known = dict(controls)
    for record in records:
        if "control" in record:
            known[record["control"]["key"]] = {"key": record["control"]["key"], "case": record["id"],
                                               **{k: record["control"][k] for k in ("output", "probe")
                                                  if k in record["control"]}}
    (out_dir / "controls.jsonl").write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in known.values()), encoding="utf-8")
    return results


def rescore(root: Path, results: dict[str, Any], out_dir: Path, client: Client) -> dict[str, Any]:
    """Judge saved answers again with today's checks and rubric: one call per case, and nothing else is rerun.

    Use it after changing the judge, so that the baseline and later runs are scored the same way.
    """
    config = load_config(root)
    cases = {case["id"]: case for case in load_cases(root / GOLDEN / "cases")}
    originals = original_characters(root)
    ledger = Ledger()

    def score(record):
        if "output" not in record:
            return record
        try:
            return {**record, **_score_answer(cases[record["id"]], record["output"], client, ledger, config, originals)}
        except Exception as error:  # noqa: BLE001 - keep the other cases, and let the gate see this one
            return {**record, "errors": [*record["errors"], f"rescore: {type(error).__name__}: {error}"]}

    with ThreadPoolExecutor(max_workers=max(1, int(config.get("workers", 4)))) as pool:
        records = list(pool.map(score, results["cases"]))
    rescored = {**results, "cases": records, "rescored": {
        "created": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), "commit": git_commit(root),
        "judge": config["models"]["judge"], "cost_usd": ledger.cost(config.get("prices", {}))}}
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "results.json").write_text(json.dumps(rescored, indent=1, ensure_ascii=False), encoding="utf-8")
    return rescored
