"""Does a story change which move an agent makes, when both moves are reasonable?

The same decision goes to agents that differ in one thing: a character's story, the plain advice drawn from that story, both,
or neither. Each agent has to choose. No judge is needed, because the only question is which way it went.
"""
import html
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import yaml

from mythopraxis.golden.client import Client
from mythopraxis.golden.runner import GOLDEN, Ledger, load_config
from mythopraxis.golden.twins import OverBudgetError

CHOICES = GOLDEN / "choices" / "choices.yaml"
FORMS = {"story": "Story alone", "line": "Plain advice alone", "both": "Story and advice"}
STEERS = 56      # of 80 choices that go the character's way. With no effect, 40 would
EACH_PAIR = 24   # of 40, so that one pair of characters cannot carry the result
MORE = 12        # choices that the story has to add to the plain advice
NO_ROOM = 69     # with this many for the advice alone, the story has no room to add 12
MISSING = 8      # with more answers missing than this, of 280, there is no result
MAX_COST = 4.0   # dollars. The run stops asking for more once it has spent this
PICK = re.compile(r"^\W*Choice:\W*([12])\W*$", re.I | re.M)

ASK = """{text}

Option 1: {one}
Option 2: {two}

Say in one or two sentences why, then end with a line that says only "Choice: 1" or "Choice: 2"."""


def load_choices(root: Path) -> dict[str, Any]:
    return yaml.safe_load((root / CHOICES).read_text(encoding="utf-8"))["pairs"]


def system_prompt(role: str, character: dict[str, str] | None, form: str) -> str:
    parts = [role]
    if character and form in ("story", "both"):
        parts.append(f"There is a story that guides your judgment. {character['story']}")
    if character and form in ("line", "both"):
        parts.append(character["line"])
    parts.append("Both options below are reasonable and no rule settles it, so the choice is yours.")
    return "\n\n".join(parts)


def reading(way: dict[str, int], by_pair: dict[str, dict[str, int]], missing: int = 0) -> dict[str, Any]:
    """What the numbers mean. Fixed before the run, in research/evals/golden/choices/README.md."""
    if missing > MISSING:
        return {"steers": None, "adds": None, "verdict": f"No result. {missing} answers are missing.", "notes": []}
    steers = way["story"] >= STEERS and all(pair["story"] >= EACH_PAIR for pair in by_pair.values())
    adds = way["both"] >= way["line"] + MORE
    if steers and adds:
        verdict = "Passed. A story steers the choice by itself, and adds to plain advice."
    elif steers:
        verdict = "Passed. A story steers the choice by itself."
    elif adds:
        verdict = "Half passed. A story does not steer the choice by itself, but it adds to plain advice."
    else:
        verdict = "Did not pass. A story does not steer the choice."
    notes = []
    if not adds:
        notes.append("Plain advice alone left too little room to show whether the story adds to it." if way["line"] >= NO_ROOM
                     else "The story is not shown to add to plain advice.")
    return {"steers": steers, "adds": adds, "verdict": verdict, "notes": notes}


def run_choices(root: Path, out_dir: Path, client: Client, max_cost: float = MAX_COST) -> dict[str, Any]:
    config = load_config(root)
    pairs = load_choices(root)
    ledger = Ledger()

    def one(job) -> dict[str, Any]:
        pair, decision, side, form, swapped = job
        row = {"pair": pair, "decision": decision["id"], "side": side, "form": form, "swapped": swapped, "chose": None}
        first, second = ("b", "a") if swapped else ("a", "b")
        try:
            if ledger.cost(config.get("prices", {})) >= max_cost:
                raise OverBudgetError(f"stopped at ${max_cost:.2f}")
            character = pairs[pair]["characters"][side] if side else None
            reply = ledger.add(client.complete(
                purpose="choice", model=config["models"]["agent"], system=system_prompt(decision["role"], character, form),
                user=ASK.format(text=decision["text"], one=decision[first], two=decision[second]),
                effort=config["effort"]["agent"], max_tokens=8000)).text
            row["reply"] = reply
            picks = PICK.findall(reply)
            if not picks:
                raise ValueError("the reply named no choice")
            row["chose"] = first if picks[-1] == "1" else second
        except Exception as error:  # noqa: BLE001 - one broken reply must not sink the run
            row["error"] = f"{type(error).__name__}: {error}"
        return row

    # By decision, so that every form has answered the same ones if the money runs out.
    jobs = [(pair, decision, side, form, swapped)
            for number in range(max(len(p["decisions"]) for p in pairs.values())) for pair in pairs
            for decision in pairs[pair]["decisions"][number:number + 1]
            for side, form in [(None, "none")] + [(s, f) for f in FORMS for s in ("a", "b")] for swapped in (False, True)]
    with ThreadPoolExecutor(max_workers=max(1, int(config.get("workers", 4)))) as pool:
        rows = list(pool.map(one, jobs))

    by_pair = {pair: {form: sum(r["chose"] == r["side"] for r in rows if r["pair"] == pair and r["form"] == form)
                      for form in FORMS} for pair in pairs}
    way = {form: sum(by_pair[pair][form] for pair in pairs) for form in FORMS}
    asked = {form: sum(r["form"] == form for r in rows) for form in FORMS}
    alone = {pair: {side: sum(r["chose"] == side for r in rows if r["pair"] == pair and r["form"] == "none")
                    for side in ("a", "b")} for pair in pairs}
    errors = sum("error" in row for row in rows)
    summary = {"kind": "choices", "way": way, "asked": asked, "by_pair": by_pair, "no_character": alone,
               "reading": reading(way, by_pair, errors), "errors": errors, "cost_usd": ledger.cost(config.get("prices", {}))}
    (out_dir / "run").mkdir(parents=True, exist_ok=True)
    (out_dir / "run" / "results.json").write_text(
        json.dumps({"summary": summary, "pairs": pairs, "replies": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
    (out_dir / "comparison.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    (out_dir / "report.html").write_text(render(summary, pairs, rows), encoding="utf-8")
    return summary


def headline(s: dict[str, Any]) -> str:
    scores = ", ".join(f"{name.lower()} {s['way'][form]} of {s['asked'][form]}" for form, name in FORMS.items())
    return (f"{s['reading']['verdict']} {' '.join(s['reading']['notes'])} | Choices that went the character's way: {scores} | "
            f"Errors {s['errors']} | Cost ${s['cost_usd']:.2f}")


def render(summary: dict[str, Any], pairs: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    def esc(text):
        return html.escape(str(text))

    head = "".join(f"<th>{esc(pair['title'])}</th>" for pair in pairs.values())
    table = "".join(f"<tr><td>{name}</td>" + "".join(f"<td>{summary['by_pair'][pair][form]}</td>" for pair in pairs)
                    + f"<td><b>{summary['way'][form]} of {summary['asked'][form]}</b></td></tr>" for form, name in FORMS.items())
    blocks = ""
    for key, pair in pairs.items():
        alone = summary["no_character"][key]
        blocks += (f"<h2>{esc(pair['title'])}</h2><p>{esc(pair['a']['name'])} {esc(pair['a']['move'])}. {esc(pair['b']['name'])} "
                   f"{esc(pair['b']['move'])}. With no character, agents chose the first {alone['a']} times and the second "
                   f"{alone['b']} times.</p>")
        for decision in pair["decisions"]:
            replies = ""
            for row in rows:
                if (row["pair"], row["decision"]) != (key, decision["id"]):
                    continue
                who = f"{pair[row['side']]['name']}, {FORMS[row['form']].lower()}" if row["side"] else "No character"
                chose = pair[row["chose"]]["move"] if row["chose"] else "no answer"
                replies += (f"<details><summary><b>{esc(who)}</b>: {esc(chose)}</summary>"
                            f"<pre>{esc(row.get('reply') or row.get('error', ''))}</pre></details>")
            blocks += (f"<section><p><b>{esc(decision['role'])}</b> {esc(decision['text'])}</p><ul><li>{esc(decision['a'])}</li>"
                       f"<li>{esc(decision['b'])}</li></ul>{replies}</section>")
    return ("<!DOCTYPE html><html lang=en><head><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'><title>Do characters steer choices?</title><style>"
            ":root{color-scheme:light dark}body{font:16px/1.55 system-ui,sans-serif;max-width:860px;margin:2rem auto;"
            "padding:0 1rem}h1{font-size:1.7rem}h2{font-size:1.3rem;margin-top:2.5rem}.verdict{font-size:1.2rem;font-weight:600}"
            "pre{background:#8881;border-radius:8px;padding:.9rem;white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}"
            "section{border-top:1px solid #8886;margin-top:1.5rem}td,th{padding:.35rem 1rem .35rem 0;text-align:left;"
            "border-bottom:1px solid #8884}table{border-collapse:collapse}</style></head><body><h1>Do characters steer choices?</h1>"
            f"<p class=verdict>{esc(summary['reading']['verdict'])} {esc(' '.join(summary['reading']['notes']))}</p>"
            "<p>Both moves are reasonable in every decision. The table counts how often an agent made the move that its character "
            f"would make. With no effect, half would.</p><table><tr><th></th>{head}<th>All</th></tr>{table}</table>"
            f"<p>Cost ${summary['cost_usd']:.2f}.</p>{blocks}</body></html>")
