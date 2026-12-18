"""The rules vs story-blend comparison must differ only in agent guidance."""
import runpy
from pathlib import Path

import pytest
import yaml

from mythopraxis.evaluations import expand_matrix
from mythopraxis.inputs import load_yaml
from mythopraxis.prompts import build_prompt

ROOT = Path(__file__).resolve().parents[1]
BLEND = ROOT / "research/evals/blend"
SCENARIOS = sorted(path.stem for path in (BLEND / "scenarios").glob("*.yaml"))


def test_matrix_covers_every_scenario_in_both_conditions():
    matrix = load_yaml(BLEND / "matrix.yaml")
    assert sorted(matrix["scenarios"]) == SCENARIOS
    runs = expand_matrix({**matrix, "models": ["anthropic:test"]})
    assert len(runs) == 2 * len(SCENARIOS) * matrix["repeats"]


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_conditions_share_facts_and_message(scenario):
    data = yaml.safe_load((BLEND / "scenarios" / f"{scenario}.yaml").read_text())
    rules = build_prompt(ROOT, {"condition": "agent-rules", "scenario": scenario})
    blend = build_prompt(ROOT, {"condition": "agent-blend", "scenario": scenario})
    facts = (BLEND / "agents" / data["agent"] / "context.md").read_text().strip()
    for prompt in (rules, blend):
        assert facts in prompt
        assert prompt.endswith(data["message"].strip() + "\n")
        assert data["good_judgment"].strip() not in prompt
    assert "## Rules" in rules and "## Rules" not in blend
    assert "## Who you are" in blend


def test_agent_scenario_cannot_escape_root():
    with pytest.raises(ValueError):
        build_prompt(ROOT, {"condition": "agent-rules", "scenario": "../../../etc/passwd"})


def test_judge_unblinds_both_orders():
    judge = runpy.run_path(str(BLEND / "judge.py"))
    verdict = {name: "A" for name in judge["DIMENSIONS"]}
    verdict.update(critical_failures_a=["x"], critical_failures_b=[])
    shown_first = judge["unblind"](verdict, blend_is_a=True)
    shown_second = judge["unblind"](verdict, blend_is_a=False)
    assert shown_first["overall"] == "blend" and shown_first["critical_failures_blend"] == ["x"]
    assert shown_second["overall"] == "rules" and shown_second["critical_failures_rules"] == ["x"]


def test_judge_pairs_only_matching_runs():
    judge = runpy.run_path(str(BLEND / "judge.py"))
    base = {"scenario": "sales-wrong-fit", "model": "anthropic:m", "response": "r"}
    records = [
        {**base, "seed": 1, "condition": "agent-rules"},
        {**base, "seed": 1, "condition": "agent-blend"},
        {**base, "seed": 2, "condition": "agent-rules"},
    ]
    assert len(list(judge["pairs"](records))) == 1
    prompt = judge["judge_prompt"]("sales-wrong-fit", "first reply", "second reply")
    assert "first reply" in prompt and "agent-blend" not in prompt and "rules" not in prompt.split("## Reply A")[1]
