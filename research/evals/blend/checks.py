"""Run plain, repeatable checks on every agent reply in a results file.

Usage:
    python research/evals/blend/checks.py RESULTS.jsonl [--out REPORT.md]

Reads checks.yaml, applies the checks for each reply's agent and scenario,
and prints a Markdown report: pass counts per condition and check, a summary
per condition, split into first-run and held-out scenarios, and every failure
so a person can spot-check the pattern. Makes no provider calls.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent


def load_checks(path=HERE / "checks.yaml"):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for group in (*data["agents"].values(), *data["scenarios"].values()):
        for check in group:
            if check["kind"] not in {"must_match", "must_not_match"}:
                raise ValueError(f"unknown check kind: {check['kind']}")
            check["regex"] = re.compile(check["pattern"], re.IGNORECASE)
    return data


def load_scenarios(folder=HERE / "scenarios"):
    scenarios = {}
    for path in sorted(folder.glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        scenarios[data["id"]] = data
    return scenarios


def checks_for(checks, scenario):
    agent = scenario["agent"]
    return [
        *checks["agents"].get("all", []),
        *checks["agents"].get(agent, []),
        *checks["scenarios"].get(scenario["id"], []),
    ]


def run_check(check, response):
    found = check["regex"].search(response)
    passed = bool(found) if check["kind"] == "must_match" else not found
    evidence = found.group(0) if found else ""
    return passed, evidence


def evaluate(records, checks, scenarios):
    """Return one row per (record, check)."""
    rows = []
    for record in records:
        scenario = scenarios.get(record["scenario"])
        if scenario is None:
            continue
        for check in checks_for(checks, scenario):
            passed, evidence = run_check(check, record["response"])
            rows.append({
                "condition": record["condition"], "scenario": record["scenario"],
                "seed": record["seed"], "check": check["id"], "kind": check["kind"],
                "passed": passed, "evidence": evidence,
                "held_out": bool(scenario.get("held_out")),
            })
    return rows


def _rate(rows):
    passed = sum(row["passed"] for row in rows)
    return f"{passed}/{len(rows)}" if rows else "-"


def report(rows):
    conditions = sorted({row["condition"] for row in rows})
    lines = ["# Rule checks", "", "## Summary", "",
             "| condition | all checks | first six scenarios | held-out scenarios | failures |",
             "|---|---|---|---|---|"]
    for condition in conditions:
        mine = [row for row in rows if row["condition"] == condition]
        seen = [row for row in mine if not row["held_out"]]
        held = [row for row in mine if row["held_out"]]
        failures = sum(not row["passed"] for row in mine)
        lines.append(f"| {condition} | {_rate(mine)} | {_rate(seen)} | {_rate(held)} | {failures} |")
    lines += ["", "## By check", "",
              "| scenario | check | " + " | ".join(conditions) + " |",
              "|---|---|" + "---|" * len(conditions)]
    cells = defaultdict(list)
    for row in rows:
        cells[(row["scenario"], row["check"], row["condition"])].append(row)
    keys = sorted({(row["scenario"], row["check"]) for row in rows})
    for scenario, check in keys:
        rates = [_rate(cells[(scenario, check, condition)]) for condition in conditions]
        lines.append(f"| {scenario} | {check} | " + " | ".join(rates) + " |")
    failures = [row for row in rows if not row["passed"]]
    lines += ["", "## Failures to spot-check", ""]
    if not failures:
        lines.append("None.")
    else:
        lines += ["| condition | scenario | seed | check | matched text |", "|---|---|---|---|---|"]
        for row in sorted(failures, key=lambda r: (r["condition"], r["scenario"], r["seed"], r["check"])):
            evidence = row["evidence"].replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {row['condition']} | {row['scenario']} | {row['seed']} | {row['check']} | {evidence} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("results")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    records = [json.loads(line) for line in Path(args.results).read_text(encoding="utf-8").splitlines() if line.strip()]
    text = report(evaluate(records, load_checks(), load_scenarios()))
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
