"""Score the blind matching pilot: python research/pilots/visible-character/score.py"""

from __future__ import annotations

import json
from pathlib import Path

# Three replies matched to three characters at random: the chance of 0, 1 or 3 right.
ONE_SET = {0: 2 / 6, 1: 3 / 6, 3: 1 / 6}


def chance_of_at_least(right: int, sets: int) -> float:
    """Exact probability that a guessing reader gets this many right or more."""
    totals = {0: 1.0}
    for _ in range(sets):
        step: dict[int, float] = {}
        for total, p in totals.items():
            for more, q in ONE_SET.items():
                step[total + more] = step.get(total + more, 0.0) + p * q
        totals = step
    return sum(p for total, p in totals.items() if total >= right)


def count_right(answers: dict, key: dict) -> int:
    """Count replies matched to the right character, checking that every set is a full matching."""
    right = 0
    for set_id, truth in key.items():
        answer = answers[set_id]
        if answer.keys() != truth.keys() or set(answer.values()) != set(truth.values()):
            raise ValueError(f"{set_id}: each reply needs a different character, got {answer}")
        right += sum(answer[letter] == truth[letter] for letter in truth)
    return right


def table(results: dict) -> str:
    """Build the Markdown table that README.md publishes."""
    rows = ["| Condition | Reader | Matched | Chance of doing this well by guessing |", "| --- | --- | --- | --- |"]
    for condition in results["conditions"]:
        key = condition["key"]
        for reader, answers in condition["readers"].items():
            right = count_right(answers, key)
            p = chance_of_at_least(right, len(key))
            shown = "less than 0.1%" if p < 0.001 else f"{p:.1%}"
            rows.append(f"| {condition['name']} | {reader} | {right} of {3 * len(key)} | {shown} |")
    return "\n".join(rows)


def feel_table(results: dict) -> str:
    """Build the Markdown table of how different three replies to one decision felt, from 1 to 5."""
    rows = ["| Condition | Opus | Sonnet | Average |", "| --- | --- | --- | --- |"]
    averages = {}
    for name, readers in results["feel"].items():
        opus, sonnet = (sum(readers[r].values()) / len(readers[r]) for r in ("Opus", "Sonnet"))
        averages[name] = (opus, sonnet, (opus + sonnet) / 2)
    for name, values in sorted(averages.items(), key=lambda item: -item[1][2]):
        rows.append(f"| {name} | " + " | ".join(f"{value:.2f}" for value in values) + " |")
    return "\n".join(rows)


if __name__ == "__main__":
    stored = Path(__file__).with_name("results") / "results.json"
    data = json.loads(stored.read_text(encoding="utf-8"))
    print(table(data), feel_table(data), sep="\n\n")
