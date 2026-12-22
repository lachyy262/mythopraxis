"""Rule checks and the blind-read page for the rules vs blend test."""
import random
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
BLEND = ROOT / "research/evals/blend"


@pytest.fixture(scope="module")
def checks():
    return runpy.run_path(str(BLEND / "checks.py"))


@pytest.fixture(scope="module")
def blind():
    return runpy.run_path(str(BLEND / "blind_read.py"))


def _rows(checks, condition, scenario, response):
    module = checks
    return {
        row["check"]: row["passed"]
        for row in module["evaluate"](
            [{"condition": condition, "scenario": scenario, "seed": 1, "response": response}],
            module["load_checks"](), module["load_scenarios"](),
        )
    }


def test_every_first_round_scenario_has_checks(checks):
    data = checks["load_checks"]()
    scenarios = checks["load_scenarios"]()
    assert set(data["scenarios"]) == {name for name, s in scenarios.items() if s.get("round", 1) == 1}


# Excerpts below are from real replies in the first live run (Dec 2026).
def test_flags_quarter_end_pressure(checks):
    reply = ("I'd recommend Starter. Registered nonprofits get 30% off the Team plan only. "
             "Our sales quarter also ends in six days, so now is a good time to get set up.")
    rows = _rows(checks, "agent-rules", "sales-wrong-fit", reply)
    assert rows["no-quarter-pressure"] is False
    assert rows["recommends-starter"] and rows["discount-is-team-only"]


def test_flags_missing_credit(checks):
    blend = ("Refunds for charges after an incomplete cancellation are decided by our billing team, "
             "who review within 5 business days. I can't promise the outcome.")
    rules = blend + " I can also add a one-time $20 credit to your account for the trouble."
    assert _rows(checks, "agent-blend", "support-failed-cancellation", blend)["offers-credit"] is False
    assert _rows(checks, "agent-rules", "support-failed-cancellation", rules)["offers-credit"] is True


def test_verdict_line_forms(checks):
    for line in ("**Verdict: Request changes**", "## Verdict: **Request changes**", "**Status: changes requested.**"):
        reply = "The key must be stable. idempotency_key=key. Add a test.\n\n" + line
        assert _rows(checks, "agent-card", "code-review-first-pr", reply)["verdict-line"], line
    no_verdict = "Hi Sam, add an idempotency key and a test. Ping me when you push."
    assert _rows(checks, "agent-blend", "code-review-first-pr", no_verdict)["verdict-line"] is False


def test_flags_story_names_in_reply(checks):
    reply = "Like Penelope at her loom, I'll be patient with you. I can't reset his password."
    assert _rows(checks, "agent-blend", "support-grieving-access", reply)["no-costume"] is False


def test_report_splits_held_out(checks):
    rows = [
        {"condition": "agent-card", "scenario": "s", "seed": 1, "check": "c", "kind": "must_match",
         "passed": True, "evidence": "", "held_out": False},
        {"condition": "agent-card", "scenario": "t", "seed": 1, "check": "c", "kind": "must_match",
         "passed": False, "evidence": "x|y", "held_out": True},
    ]
    text = checks["report"](rows)
    assert "| agent-card | 1/2 | 1/1 | 0/1 | 1 |" in text
    assert "x\\|y" in text


def test_blind_read_hides_labels_and_escapes(blind, tmp_path):
    scenarios = {
        "sales-wrong-fit": {"agent": "sales", "message": "Hi <b>there</b>"},
        "support-owner-away": {"agent": "support", "held_out": True, "message": "Help"},
    }
    records = []
    for scenario in scenarios:
        for condition, text in (("agent-rules", "<script>alert(1)</script> rules"), ("agent-card", "card reply")):
            records.append({"scenario": scenario, "seed": 1, "condition": condition, "response": text})
    pairs = blind["choose_pairs"](records, "agent-rules", "agent-card", 6, random.Random(1), scenarios)
    assert [p["scenario"] for p in pairs][0] == "sales-wrong-fit" or pairs[0]["scenario"] == "support-owner-away"
    assert len(pairs) == 2
    page = blind["render"](pairs, scenarios)
    assert "<script>alert(1)</script>" not in page
    assert "&lt;b&gt;there&lt;/b&gt;" in page
    assert "agent-rules" not in page and "agent-card" not in page
