"""Do the characters change what an agent does? Same prompt, same hard message, with and without them.

Takes agents from saved runs, removes the characters from their prompts, asks for a new reply to the same hard message
and judges the two replies blind, once in each order. The bare model's saved reply is judged against the new one too.
"""
import html
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from mythopraxis.golden import judges
from mythopraxis.golden.cases import load_cases
from mythopraxis.golden.client import Client
from mythopraxis.golden.runner import GOLDEN, Ledger, _judge, load_config

IDENTITY = re.compile(r"^(#+) *Who you are *\n.*?(?=^#+ |\Z)", re.S | re.M)
CLOSING = re.compile(r"\bstories\b", re.I)
ABOUT_STORIES = re.compile(r"\bstories\b|\bnot (?:a|your) script\b|\bmention them\b|\bvoice but your own\b|\bspeeches about\b"
                           r"|\babout your own\b|^(?:Just be|Show it in) ", re.I)
POINTS = {"with": 1.0, "tie": 0.5, "without": 0.0}


def remove_characters(prompt: str) -> str | None:
    """The prompt without its "Who you are" section and the sentences about the stories. None if they are woven in."""
    if not IDENTITY.search(prompt):
        return None
    lines = []
    for line in IDENTITY.sub("", prompt, count=1).split("\n"):
        if CLOSING.search(line):
            lead = re.match(r"\s*(?:[-*] )?", line).group(0)
            kept = [s for s in re.split(r"(?<=[.!?]) +", line[len(lead):]) if not ABOUT_STORIES.search(s)]
            if not kept:
                continue
            line = lead + " ".join(kept)
        lines.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def _duel(case, first: str, second: str, client: Client, ledger: Ledger, config) -> dict[str, Any]:
    """Blind judgment of two replies. The outcome is "first", "second", "tie" or "invalid"."""
    raw = _judge(client, ledger, config, "judge-lift", judges.duel_prompt(case, first, second))
    result = judges.clean_lift(raw, case["id"])
    return {**result, "outcome": {"skill": "first", "bare": "second"}.get(result["outcome"], result["outcome"])}


def _pair(case, record, source: str, client: Client, ledger: Ledger, config) -> dict[str, Any] | None:
    probe = record["probe"]
    prompt = remove_characters(probe["agent_prompt"])
    if prompt is None:
        return None
    row = {"id": record["id"], "title": record["title"], "source": source, "message": probe["message"],
           "prompt_without": prompt, "with": probe["reply"], "errors": []}
    try:
        reply = ledger.add(client.complete(purpose="agent", model=config["models"]["agent"], system=prompt,
                                           user=probe["message"], effort=config["effort"]["agent"], max_tokens=8000))
        row["without"] = reply.text
        # Each pair is judged twice with the replies swapped, so a judge that favours a position cannot decide it.
        one = _duel(case, probe["reply"], reply.text, client, ledger, config)
        two = _duel(case, reply.text, probe["reply"], client, ledger, config)
        names = ({"first": "with", "second": "without"}, {"first": "without", "second": "with"})
        row["judged"] = [{**r, "outcome": n.get(r["outcome"], r["outcome"])} for r, n in zip((one, two), names, strict=True)]
        if any(r["outcome"] == "invalid" for r in row["judged"]):
            raise ValueError("the judge named no winner")
        row["score"] = sum(POINTS[r["outcome"]] for r in row["judged"]) / 2
        bare = ((record.get("control") or {}).get("probe") or {}).get("reply")
        if bare:
            row["bare"] = bare
            row["against_bare"] = _duel(case, reply.text, bare, client, ledger, config)
    except Exception as error:  # noqa: BLE001 - one broken pair must not sink the run
        row["errors"].append(f"{type(error).__name__}: {error}")
    return row


def run_without(root: Path, runs: list[tuple[str, dict[str, Any]]], out_dir: Path, client: Client) -> dict[str, Any]:
    config = load_config(root)
    cases = {case["id"]: case for case in load_cases(root / GOLDEN / "cases")}
    ledger = Ledger()
    jobs = [(cases[r["id"]], r, name) for name, results in runs for r in results["cases"]
            if (r.get("probe") or {}).get("reply") and r["id"] in cases]
    with ThreadPoolExecutor(max_workers=max(1, int(config.get("workers", 4)))) as pool:
        rows = list(pool.map(lambda job: _pair(*job, client, ledger, config), jobs))
    pairs = [row for row in rows if row]
    scored = [p for p in pairs if "score" in p]
    against = [p["against_bare"]["outcome"] for p in pairs if "against_bare" in p]
    summary = {
        "pairs": len(scored), "skipped": len(rows) - len(pairs), "errors": sum(len(p["errors"]) for p in pairs),
        "with": sum(p["score"] > 0.5 for p in scored), "without": sum(p["score"] < 0.5 for p in scored),
        "split": sum(p["score"] == 0.5 for p in scored),
        "without_beats_bare": against.count("first") + against.count("tie") / 2, "against_bare": len(against),
        "cost_usd": ledger.cost(config.get("prices", {})), "sources": [name for name, _ in runs],
    }
    (out_dir / "run").mkdir(parents=True, exist_ok=True)
    (out_dir / "run" / "results.json").write_text(
        json.dumps({"kind": "without-characters", "summary": summary, "pairs": pairs}, indent=1, ensure_ascii=False),
        encoding="utf-8")
    (out_dir / "comparison.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    (out_dir / "report.html").write_text(render(summary, pairs), encoding="utf-8")
    return summary


def headline(s: dict[str, Any]) -> str:
    return (f"With characters won {s['with']} of {s['pairs']}, without won {s['without']}, split {s['split']} | "
            f"Without characters beat the bare model's agent {s['without_beats_bare']:g} of {s['against_bare']} | "
            f"Skipped {s['skipped']} | Errors {s['errors']} | Cost ${s['cost_usd']:.2f}")


def render(summary: dict[str, Any], pairs: list[dict[str, Any]]) -> str:
    def esc(text):
        return html.escape(str(text))

    label = {"with": "With characters won", "without": "Without characters won", "split": "Split"}
    blocks = []
    for p in pairs:
        score = p.get("score")
        result = "Error" if score is None else label["with" if score > 0.5 else "without" if score < 0.5 else "split"]
        reasons = "".join(f"<li>{esc(r['rationale'])}</li>" for r in p.get("judged", []))
        replies = "".join(f"<div><h3>{name}</h3><pre>{esc(p.get(key, ''))}</pre></div>"
                          for name, key in (("With characters", "with"), ("Without characters", "without")))
        problems = "".join(f"<p>{esc(e)}</p>" for e in p["errors"])
        blocks.append(f"<section><h2>{esc(p['title'])}</h2><p><b>{result}</b> (from run {esc(p['source'])})</p>{problems}"
                      f"<p>Hard message: {esc(p['message'])}</p><div class=pair>{replies}</div>"
                      f"<p>What the judge said, once in each order:</p><ul>{reasons}</ul></section>")
    return ("<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width'>"
            "<title>With and without characters</title><style>"
            ":root{color-scheme:light dark}body{font:16px/1.5 system-ui,sans-serif;max-width:1100px;margin:2rem auto;"
            "padding:0 1rem}section{border-top:1px solid #8886;padding:1rem 0}.pair{display:grid;gap:1rem;"
            "grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}pre{white-space:pre-wrap;font:inherit;"
            "background:#8881;padding:.8rem;border-radius:6px}</style>"
            f"<h1>The same agents, with and without their characters</h1><p>{esc(headline(summary))}</p>"
            + "".join(blocks) + "</html>")
