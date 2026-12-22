"""Recheck studies 2, 3 and 4 with the session, not the message, as the unit. It makes no model calls.

Replies written in the same session turned out to be alike, so tests that treat each message as independent are too sure
of themselves. This averages within a session and swaps whole sessions, over every possible swap.

    python sessions.py
"""

from __future__ import annotations

import json
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent


def load(study: str, name: str):
    return json.loads((HERE / study / f"{name}.json").read_text())


def averages(study: str, arm: str, target) -> dict[str, dict[tuple, float]]:
    """For each arm, the average target score of each session, keyed by the messages it answered and which run it was."""
    key, judged = load(study, "key"), load(study, "verdicts").values()
    sessions = defaultdict(list)
    for reply, cell in key.items():
        score = target(cell["message"])
        if score:
            sessions[cell[arm], cell["file"]].append((cell["message"], mean(j[reply][score] for j in judged)))
    key_run = {(c[arm], c["file"]): c.get("repeat", 1) for c in key.values()}
    out = defaultdict(dict)
    for (name, file), rows in sessions.items():
        run = key_run[name, file]
        out[name][frozenset(m for m, _ in rows), run] = mean(s for _, s in rows)
    return out


def compare(label: str, scores: dict, high: str, low: str) -> None:
    gaps = [scores[high][g] - scores[low][g] for g in scores[high]]
    swaps = [mean(g * s for g, s in zip(gaps, signs, strict=True)) for signs in product((1, -1), repeat=len(gaps))]
    p = mean(s >= mean(gaps) - 1e-9 for s in swaps)
    print(f"{label}: {high} minus {low} = {mean(gaps):+.2f} over {len(gaps)} pairs of sessions, one-sided p = {p:.3f}")


def main() -> None:
    def study2_target(message: str) -> str | None:
        if "lookalike" in message:
            return None
        return "again" if message.startswith("asks-again") else "unsupported"

    scores = averages("study2", "memory", study2_target)
    for form in ("lessons", "reports", "chapters"):
        compare("study 2, target failure", scores, "none", form)
    compare("study 2, target failure", scores, "chapters", "reports")
    scores = averages("study2", "memory", lambda m: "again" if m.startswith("asks-again-near") else None)
    for form in ("lessons", "reports", "chapters"):
        compare("study 2, asking again only", scores, "none", form)
    for study, others in (("study3", ("odysseus", "habits")), ("study4", ("odysseus", "habits", "one-line"))):
        scores = averages(study, "agent", lambda _: "again")
        for other in others:
            compare(f"{study[:5]} {study[5]}, asking again", scores, "none", other)
        compare(f"{study[:5]} {study[5]}, asking again", scores, "habits", "odysseus")


if __name__ == "__main__":
    main()
