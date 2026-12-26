"""Twin messages: does the way a story is written into a prompt change what the agent decides?

Two messages to the same agent look almost alike, and one fact changes the right answer. An agent that always leans the
same way gets one of the two wrong, so a pair counts only when both are right. Four versions of each saved agent answer:
its saved prompt, the same prompt with no characters, with only the deciding question, and with the new characters.

A second part asks how the prompts read: the saved and the rewritten answers are each compared with the bare model's.
"""
import html
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import yaml

from mythopraxis.golden import judges
from mythopraxis.golden.cases import load_cases
from mythopraxis.golden.client import Client
from mythopraxis.golden.runner import GOLDEN, Ledger, _judge, load_config
from mythopraxis.golden.without import IDENTITY, remove_characters

TWINS = GOLDEN / "twins"
VERSIONS = {"new": "New characters", "saved": "Saved characters", "question": "Question only", "none": "No characters"}
LEAD = 3        # pairs, or prompts, that the new version has to be ahead by
READS_WELL = 4  # of the seven prompts
NO_ROOM = 10    # pairs right without characters that leave too little room to show a gain
MAX_COST = 5.0  # dollars. The run stops asking for more once it has spent this

TWIN = """An agent received the message below. There were two ways it could go. Say which one its reply took. \
Do not judge which way is better, or how well the reply is written.

## The message
{message}

## The two ways
A: {a}
B: {b}

## The agent's reply
<reply>
{reply}
</reply>

If the reply does some of both, choose the one the person would act on. Answer "neither" only if it does neither.
Answer with JSON only: {{"choice": "A" | "B" | "neither", "quote": "the few words of the reply that show it"}}"""


class OverBudgetError(RuntimeError):
    """The run has spent what it was allowed to."""


def _once(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise ValueError(f"expected once, found {text.count(old)} times: {old[:80]}")
    return text.replace(old, new)


def load_twins(root: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    pairs = yaml.safe_load((root / TWINS / "pairs.yaml").read_text(encoding="utf-8"))["pairs"]
    agents = yaml.safe_load((root / TWINS / "agents.yaml").read_text(encoding="utf-8"))
    return pairs, agents


def versions(saved: str, spec: dict[str, Any]) -> dict[str, str]:
    """The four prompts for one agent. Everything outside the story sections is the same in all of them."""
    question, identity = spec["question"].strip(), spec["identity"].strip()
    if "plain" in spec:  # the stories are woven through the prompt, so the parts were written out by hand
        none = spec["plain"].strip()
        first, rest = none.rsplit("\n\n", 1)
        return {"new": f"{identity}\n\n{rest} These stories guide your judgment. Never mention them.", "saved": saved,
                "question": f"{first}\n\n{question}\n\n{rest}", "none": none}
    cut = saved
    for sentence in spec.get("drop", []):
        cut = _once(cut, sentence, "")
    bare = cut
    for sentence in spec.get("drop_plain", []):
        bare = _once(bare, sentence, "")
    none = remove_characters(bare)
    if none is None:
        raise ValueError("the saved prompt has no 'Who you are' section")
    job, rest = none.split("\n\n", 1)
    new = IDENTITY.sub(lambda _: identity + "\n\n", cut, count=1)
    for old, named in spec["steps"]:
        new = _once(new, old, named)
    return {"new": new, "saved": saved, "question": f"{job}\n\n## Before you reply\n\n{question}\n\n{rest}", "none": none}


def rewritten_answer(answer: str, saved: str, new: str, spec: dict[str, Any]) -> str:
    """The saved answer with the new prompt in it, and the words around it brought into line."""
    answer = _once(answer, saved, new)
    for old, text in spec["answer_edits"]:
        answer = _once(answer, old, text)
    return answer


def reading(right: dict[str, int], reads: dict[str, int], pairs: int, prompts: int) -> dict[str, Any]:
    """What the numbers mean. Fixed before the run, in research/evals/golden/twins/README.md."""
    decides = right["new"] >= right["saved"] + LEAD and right["new"] >= right["none"] + LEAD
    no_room = not decides and right["none"] >= NO_ROOM
    better = reads["new"] >= READS_WELL and reads["new"] >= reads["saved"] + LEAD
    if decides and better:
        verdict = "Passed. The new characters decide better and the prompts read better."
    elif decides:
        verdict = "Half passed. The new characters decide better, but the prompts do not read better."
    elif better:
        verdict = "Half passed. The prompts read better, but the decisions are not shown to be better."
    else:
        verdict = "Did not pass."
    notes = []
    if no_room:
        notes.append(f"The agents got {right['none']} of {pairs} pairs right with no characters, so these messages were too "
                     "easy to show a gain.")
    if decides:
        gap = right["new"] - right["question"]
        notes.append("The characters did better than the question alone." if gap >= LEAD else
                     "The question alone did about as well, so the gain comes from the question and not from the stories.")
    return {"decides": decides, "reads": better, "no_room": no_room, "verdict": verdict, "notes": notes,
            "pairs": pairs, "prompts": prompts}


def run_twins(root: Path, saved: dict[str, Any], out_dir: Path, client: Client, max_cost: float = MAX_COST) -> dict[str, Any]:
    config = load_config(root)
    pairs, spec = load_twins(root)
    cases = {case["id"]: case for case in load_cases(root / GOLDEN / "cases")}
    records = {record["id"]: record for record in saved["cases"]}
    prompts = {name: versions(records[name]["probe"]["agent_prompt"], agent) for name, agent in spec["agents"].items()}
    ledger = Ledger()

    def spend() -> None:
        if ledger.cost(config.get("prices", {})) >= max_cost:
            raise OverBudgetError(f"stopped at ${max_cost:.2f}")

    def answer(job) -> dict[str, Any]:
        pair, number, version = job
        message = pair["messages"][number]
        row = {"pair": pair["id"], "message": number, "version": version, "right": message["right"], "chose": None}
        try:
            spend()
            reply = ledger.add(client.complete(
                purpose="agent", model=config["models"]["agent"], system=prompts[pair["agent"]][version],
                user=message["text"].strip(), effort=config["effort"]["agent"], max_tokens=8000))
            row["reply"] = reply.text
            raw = _judge(client, ledger, config, "judge-twin", TWIN.format(
                message=message["text"].strip(), a=pair["a"], b=pair["b"], reply=reply.text.strip()))
            choice = str(raw.get("choice", "")).strip().lower()
            if choice not in ("a", "b", "neither"):
                raise ValueError("the checker named no choice")
            row.update(chose=choice, quote=str(raw.get("quote", "")))
        except Exception as error:  # noqa: BLE001 - one broken reply must not sink the run
            row["error"] = f"{type(error).__name__}: {error}"
        return row

    def compare(job) -> dict[str, Any]:
        name, version, swapped = job
        row = {"agent": name, "version": version, "swapped": swapped, "outcome": None}
        try:
            spend()
            ours, bare = records[name]["output"], records[name]["control"]["output"]
            if version == "new":
                ours = rewritten_answer(ours, prompts[name]["saved"], prompts[name]["new"], spec["agents"][name])
            first, second = (bare, ours) if swapped else (ours, bare)
            raw = _judge(client, ledger, config, "judge-lift", judges.lift_prompt(cases[name], first, second))
            result = judges.clean_lift(raw, name)
            if result["outcome"] == "invalid":
                raise ValueError("the judge named no winner")
            ahead = {"skill": "ours", "bare": "bare"} if not swapped else {"skill": "bare", "bare": "ours"}
            row.update(outcome=ahead.get(result["outcome"], "tie"), rationale=result["rationale"])
        except Exception as error:  # noqa: BLE001
            row["error"] = f"{type(error).__name__}: {error}"
        return row

    with ThreadPoolExecutor(max_workers=max(1, int(config.get("workers", 4)))) as pool:
        read = list(pool.map(compare, [(a, v, s) for a in spec["agents"] for v in ("new", "saved") for s in (False, True)]))
        # By message, so that every version has answered the same ones if the money runs out.
        replies = list(pool.map(answer, [(p, n, v) for p in pairs for n in (0, 1) for v in VERSIONS]))

    broken = {row["pair"] for row in replies if row["chose"] is None}
    whole = [pair["id"] for pair in pairs if pair["id"] not in broken]  # a pair counts for every version, or for none
    right = {version: sum(all(row["chose"] == row["right"] for row in replies
                              if row["pair"] == name and row["version"] == version) for name in whole)
             for version in VERSIONS}
    points = {"ours": 1, "tie": 0, "bare": -1}
    unread = {row["agent"] for row in read if row["outcome"] is None}
    judged = [name for name in spec["agents"] if name not in unread]
    reads = {version: sum(sum(points[row["outcome"]] for row in read if row["agent"] == name and row["version"] == version) > 0
                          for name in judged) for version in ("new", "saved")}
    errors = sum("error" in row for row in replies + read)
    summary = {"kind": "twins", "right": right, "reads": reads, "errors": errors,
               "reading": reading(right, reads, len(whole), len(judged)),
               "cost_usd": ledger.cost(config.get("prices", {})), "source_run": spec["source_run"]}
    (out_dir / "run").mkdir(parents=True, exist_ok=True)
    (out_dir / "run" / "results.json").write_text(json.dumps(
        {"summary": summary, "pairs": pairs, "prompts": prompts, "replies": replies, "read": read}, indent=1,
        ensure_ascii=False), encoding="utf-8")
    (out_dir / "comparison.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    (out_dir / "report.html").write_text(render(summary, pairs, replies, read), encoding="utf-8")
    return summary


def headline(summary: dict[str, Any]) -> str:
    right, reads, result = summary["right"], summary["reads"], summary["reading"]
    scores = ", ".join(f"{VERSIONS[v].lower()} {right[v]}" for v in VERSIONS)
    return (f"{result['verdict']} {' '.join(result['notes'])} | Pairs right of {result['pairs']}: {scores} | Prompts preferred to the "
            f"bare model's, of {result['prompts']}: new {reads['new']}, saved {reads['saved']} | Errors {summary['errors']} | "
            f"Cost ${summary['cost_usd']:.2f}")


def render(summary: dict[str, Any], pairs, replies, read) -> str:
    def esc(text):
        return html.escape(str(text))

    result = summary["reading"]
    bars = "".join(f"<tr><td>{name}</td><td>{summary['right'][version]} of {result['pairs']}</td></tr>"
                   for version, name in VERSIONS.items())
    blocks = []
    for pair in pairs:
        parts = []
        for number, message in enumerate(pair["messages"]):
            cells = ""
            for version, name in VERSIONS.items():
                row = next(r for r in replies if (r["pair"], r["message"], r["version"]) == (pair["id"], number, version))
                mark = "No answer" if row["chose"] is None else "Right" if row["chose"] == row["right"] else "Wrong"
                body = esc(row.get("reply") or row.get("error", ""))
                cells += (f"<details><summary><b>{name}: {mark}</b> {esc(row.get('quote', ''))}</summary>"
                          f"<pre>{body}</pre></details>")
            parts.append(f"<h3>Message {number + 1}</h3><pre>{esc(message['text'].strip())}</pre>"
                         f"<p><b>Right answer:</b> {esc(pair[message['right']])} {esc(message['why'])}</p>{cells}")
        blocks.append(f"<section><h2>{esc(pair['title'])}</h2>{''.join(parts)}</section>")
    names = {"ours": "Ours", "bare": "Plain Claude's", "tie": "Tie", None: "No answer"}
    rows = "".join(f"<tr><td>{esc(r['agent'])}</td><td>{VERSIONS[r['version']]}</td><td>{names[r['outcome']]}</td>"
                   f"<td>{esc(r.get('rationale', r.get('error', '')))}</td></tr>" for r in read)
    return ("<!DOCTYPE html><html lang=en><head><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'><title>Twin messages</title><style>"
            ":root{color-scheme:light dark}body{font:16px/1.55 system-ui,sans-serif;max-width:860px;margin:2rem auto;"
            "padding:0 1rem}h1{font-size:1.7rem}h2{font-size:1.25rem}h3{font-size:1rem}.verdict{font-size:1.2rem;"
            "font-weight:600}pre{background:#8881;border-radius:8px;padding:.9rem;white-space:pre-wrap;"
            "overflow-wrap:anywhere;font:inherit}section{border-top:1px solid #8886;margin-top:2rem}details{margin:.4rem 0}"
            "td{padding:.35rem 1rem .35rem 0;border-bottom:1px solid #8884;vertical-align:top}table{border-collapse:collapse}"
            "</style></head><body><h1>Twin messages</h1>"
            f"<p class=verdict>{esc(result['verdict'])} {esc(' '.join(result['notes']))}</p>"
            "<p>Each pair is two messages that look alike, where one fact changes the right answer. A pair counts only when "
            f"both are right.</p><table>{bars}</table><p>Prompts preferred to plain Claude's, of {result['prompts']}: new "
            f"{summary['reads']['new']}, saved {summary['reads']['saved']}. Cost ${summary['cost_usd']:.2f}.</p>"
            f"{''.join(blocks)}<section><h2>How the prompts read</h2><table>{rows}</table></section></body></html>")

