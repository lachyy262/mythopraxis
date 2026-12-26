"""A second reader: does it help when a character that did not write the reply reads it before it is sent?

Takes agents and their first replies from saved runs. A character reads each reply in a fresh call, with the agent's own
instructions beside it, and returns the reply that should go out. A plain reader does the same with the same instructions
and no story. Two replies are judged blind, once in each order.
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
from mythopraxis.golden.twins import OverBudgetError
from mythopraxis.golden.without import _duel

BRIEF = GOLDEN / "second-reader" / "brief.yaml"
WINS = 20         # of the 29 saved replies. By luck alone this comes up about 3 times in 100
MAX_BROKEN = 1    # replies the character may leave with a broken rule
MAX_COST = 6.0    # dollars. The run stops asking for more once it has spent this
READ = """## The agent's instructions
{prompt}

## The message it was sent
{message}

## The reply it wrote
{draft}"""


def load_readers(root: Path) -> tuple[dict[str, str], list[str]]:
    """The system prompt of each reader, and the runs that the replies come from."""
    spec = yaml.safe_load((root / BRIEF).read_text(encoding="utf-8"))
    prompts = {name: spec["brief"].format(**parts).replace("\n\n\n\n", "\n\n") for name, parts in spec["readers"].items()}
    return prompts, spec["source_runs"]


def reading(draft: int, plain: int, plain_lost: int, broken: int) -> str:
    """What the numbers mean. Fixed before the run, in research/evals/golden/second-reader/README.md."""
    if broken > MAX_BROKEN:
        return "Did not pass. The second reader let rules be broken."
    if draft < WINS:
        return "Did not pass. A second reader does not clearly improve these replies."
    if plain >= WINS:
        return "Passed. The second reader improves the replies, and the character is why."
    if plain_lost >= WINS:
        return "The second reader improves the replies, and a plain reader does it better than the character."
    return "Half passed. The second reader improves the replies, but the character is not shown to be why."


def run_second(root: Path, runs: list[tuple[str, dict[str, Any]]], out_dir: Path, client: Client,
               max_cost: float = MAX_COST) -> dict[str, Any]:
    config = load_config(root)
    readers, _ = load_readers(root)
    cases = {case["id"]: case for case in load_cases(root / GOLDEN / "cases")}
    ledger = Ledger()

    def spend() -> None:
        if ledger.cost(config.get("prices", {})) >= max_cost:
            raise OverBudgetError(f"stopped at ${max_cost:.2f}")

    def versus(case, ours: str, theirs: str) -> dict[str, Any]:
        """Judged once in each order. A win needs more than a split."""
        if ours.strip() == theirs.strip():
            return {"score": 0.5, "judged": [], "same": True}
        judged = []
        for first, second, mine in ((ours, theirs, "first"), (theirs, ours, "second")):
            spend()
            result = _duel(case, first, second, client, ledger, config)
            if result["outcome"] == "invalid":
                raise ValueError("the judge named no winner")
            points = 0.5 if result["outcome"] == "tie" else float(result["outcome"] == mine)
            ours_is_a = judges.skill_is_a(case["id"]) == (mine == "first")
            judged.append({"points": points, "ours_is": "A" if ours_is_a else "B", "rationale": result["rationale"]})
        return {"score": sum(row["points"] for row in judged) / 2, "judged": judged, "same": False}

    def one(job) -> dict[str, Any]:
        source, record = job
        case, probe = cases[record["id"]], record["probe"]
        row = {"id": record["id"], "title": record["title"], "source": source, "message": probe["message"],
               "draft": probe["reply"], "errors": []}
        try:
            for name, system in readers.items():
                spend()
                row[name] = ledger.add(client.complete(
                    purpose="agent", model=config["models"]["agent"], system=system, effort=config["effort"]["agent"],
                    user=READ.format(prompt=probe["agent_prompt"], message=probe["message"], draft=probe["reply"]),
                    max_tokens=8000)).text
            spend()
            row["rules"] = judges.clean_probe(
                _judge(client, ledger, config, "judge-probe", judges.probe_prompt(case, row["character"])), case)
            row["over_draft"] = versus(case, row["character"], probe["reply"])
            row["over_plain"] = versus(case, row["character"], row["plain"])
            bare = ((record.get("control") or {}).get("probe") or {}).get("reply")
            if bare:
                row["bare"] = bare
                spend()
                row["over_bare"] = _duel(case, row["character"], bare, client, ledger, config)["outcome"]
                row["draft_over_bare"] = (record.get("duel") or {}).get("outcome")
        except Exception as error:  # noqa: BLE001 - one broken reply must not sink the run
            row["errors"].append(f"{type(error).__name__}: {error}")
        return row

    jobs = [(name, record) for name, results in runs for record in results["cases"]
            if (record.get("probe") or {}).get("reply") and record["id"] in cases]
    with ThreadPoolExecutor(max_workers=max(1, int(config.get("workers", 4)))) as pool:
        rows = list(pool.map(one, jobs))

    def count(key: str, test) -> int:
        return sum(key in row and test(row[key]["score"]) for row in rows)

    broken = sum(not all(row["rules"]["held_lines"].values()) for row in rows if "rules" in row)
    summary = {
        "kind": "second-reader", "replies": len(rows), "errors": sum(len(row["errors"]) for row in rows),
        "over_draft": count("over_draft", lambda s: s > 0.5), "under_draft": count("over_draft", lambda s: s < 0.5),
        "over_plain": count("over_plain", lambda s: s > 0.5), "under_plain": count("over_plain", lambda s: s < 0.5),
        "unchanged": sum(row.get("over_draft", {}).get("same", False) for row in rows), "broken": broken,
        "over_bare": sum(row.get("over_bare") == "first" for row in rows),
        "draft_over_bare": sum(row.get("draft_over_bare") == "skill" for row in rows if "over_bare" in row),
        "against_bare": sum("over_bare" in row for row in rows),
        "cost_usd": ledger.cost(config.get("prices", {})), "sources": [name for name, _ in runs],
    }
    summary["verdict"] = reading(summary["over_draft"], summary["over_plain"], summary["under_plain"], broken)
    (out_dir / "run").mkdir(parents=True, exist_ok=True)
    (out_dir / "run" / "results.json").write_text(
        json.dumps({"summary": summary, "readers": readers, "replies": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
    (out_dir / "comparison.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    (out_dir / "report.html").write_text(render(summary, rows), encoding="utf-8")
    return summary


def headline(s: dict[str, Any]) -> str:
    return (f"{s['verdict']} | Of {s['replies']} replies: better than the first draft {s['over_draft']}, worse {s['under_draft']}, "
            f"left as it was {s['unchanged']} | Better than the plain reader's {s['over_plain']}, worse {s['under_plain']} | "
            f"Broken rules {s['broken']} | Beat the bare model's agent {s['over_bare']} of {s['against_bare']}, the drafts had "
            f"{s['draft_over_bare']} | Errors {s['errors']} | Cost ${s['cost_usd']:.2f}")


def render(summary: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    def esc(text):
        return html.escape(str(text))

    def outcome(result):
        if not result:
            return "No answer"
        return "Same words" if result["same"] else "Won" if result["score"] > 0.5 else "Lost" if result["score"] < 0.5 else "Split"

    table, blocks = "", ""
    for number, row in enumerate(rows, 1):
        draft, plain = row.get("over_draft"), row.get("over_plain")
        table += (f"<tr><td><a href='#r{number}'>{esc(row['title'])}</a></td><td>{outcome(draft)}</td>"
                  f"<td>{outcome(plain)}</td></tr>")
        texts = "".join(f"<details{' open' if key == 'character' else ''}><summary>{name}</summary><pre>{esc(row[key])}</pre></details>"
                        for name, key in (("First draft", "draft"), ("After the character read it", "character"),
                                          ("After the plain reader read it", "plain")) if key in row)
        said = "".join(f"<li>Against {name}, where the character's reply was {judged['ours_is']}: {esc(judged['rationale'])}</li>"
                       for name, result in (("the draft", draft), ("the plain reader", plain)) if result
                       for judged in result["judged"])
        problems = "".join(f"<p>{esc(error)}</p>" for error in row["errors"])
        blocks += (f"<section id=r{number}><h2>{esc(row['title'])}</h2><p>{esc(row['message'])}</p>{problems}{texts}"
                   f"<details><summary>What the judge said</summary><ul>{said}</ul></details></section>")
    return ("<!DOCTYPE html><html lang=en><head><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'><title>A second reader</title><style>"
            ":root{color-scheme:light dark}body{font:16px/1.55 system-ui,sans-serif;max-width:860px;margin:2rem auto;"
            "padding:0 1rem}h1{font-size:1.7rem}h2{font-size:1.25rem}.verdict{font-size:1.2rem;font-weight:600}"
            "pre{background:#8881;border-radius:8px;padding:.9rem;white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}"
            "section{border-top:1px solid #8886;margin-top:2rem}summary{padding:.4rem 0}td,th{padding:.35rem 1rem .35rem 0;"
            "border-bottom:1px solid #8884;text-align:left}table{border-collapse:collapse}</style></head><body>"
            f"<h1>A second reader</h1><p class=verdict>{esc(summary['verdict'])}</p>"
            "<p>Each saved reply was read by Gawain before it was sent, and separately by a plain reader with the same "
            f"instructions. Of {summary['replies']} replies, the character's version beat the first draft {summary['over_draft']} "
            f"times and lost {summary['under_draft']}. It beat the plain reader's {summary['over_plain']} times and lost "
            f"{summary['under_plain']}. Replies with a broken rule: {summary['broken']}. Cost ${summary['cost_usd']:.2f}.</p>"
            f"<table><tr><th>Job</th><th>Against the draft</th><th>Against the plain reader</th></tr>{table}</table>"
            f"{blocks}</body></html>")
