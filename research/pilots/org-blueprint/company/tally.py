"""Score the invented-company judgment test from the saved answers and verdicts. Makes no model calls."""

import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ("none", "why", "story")


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def main():
    runs, order, scenarios = load("key.json"), load("map.json"), load("scenarios.json")
    unusual = {s["id"] for s in scenarios if s["unusual"]}
    first, second = ({}, {})
    for part in range(3):
        first |= load(f"judge/part{part}-j1.json")
        second |= load(f"judge/part{part}-j2.json")
    print(f"judges agreed on {sum(first[k] == second[k] for k in order)} of {len(order)}")
    cells = defaultdict(list)
    per_run, per_scenario = defaultdict(int), defaultdict(int)
    for answer, code in order.items():
        model, arm, repeat = runs[code]
        scenario = int(answer.split(".")[0])
        match = first[answer] and second[answer]
        cells[model, arm].append(match)
        cells["both", arm].append(match)
        if scenario in unusual:
            cells["both, unusual only", arm].append(match)
        per_run[model, arm, repeat] += match
        per_scenario[scenario, arm] += match
    for group in ("opus", "haiku", "both", "both, unusual only"):
        print(group, {a: f"{sum(c := cells[group, a])}/{len(c)} = {100 * sum(c) / len(c):.1f}%" for a in ARMS})
    print("by run", {f"{m}-{a}": [per_run[m, a, r] for r in (1, 2, 3)] for m in ("opus", "haiku") for a in ARMS})
    for a, b in (("why", "none"), ("story", "none"), ("story", "why")):
        gaps = [per_scenario[s["id"], a] - per_scenario[s["id"], b] for s in scenarios]
        print(f"{a} v {b}: better on {sum(g > 0 for g in gaps)} situations, worse on {sum(g < 0 for g in gaps)}")
    print("story v why gaps", {s["id"]: d for s in scenarios if (d := per_scenario[s["id"], "story"] - per_scenario[s["id"], "why"])})


if __name__ == "__main__":
    main()
