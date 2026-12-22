"""The rules vs story-blend comparison must differ only in agent guidance."""
import json
import random
import runpy
from pathlib import Path

import pytest
import yaml

from mythopraxis.evaluations import expand_matrix
from mythopraxis.inputs import load_yaml
from mythopraxis.prompts import build_prompt

NAMES = ("Hermes", "Cordelia", "Penelope", "Portia", "Daedalus", "Mentor", "Telemachus", "Icarus", "Venice")
ROOT = Path(__file__).resolve().parents[1]
BLEND = ROOT / "research/evals/blend"
ROUNDS = {
    path.stem: yaml.safe_load(path.read_text(encoding="utf-8")).get("round", 1)
    for path in (BLEND / "scenarios").glob("*.yaml")
}
SCENARIOS = sorted(name for name, number in ROUNDS.items() if number == 1)
SECOND_ROUND = sorted(name for name, number in ROUNDS.items() if number == 2)


def test_matrix_covers_every_scenario_in_both_conditions():
    matrix = load_yaml(BLEND / "matrix.yaml")
    assert sorted(matrix["scenarios"]) == SCENARIOS
    runs = expand_matrix({**matrix, "models": ["anthropic:test"]})
    assert len(runs) == len(matrix["conditions"]) * len(SCENARIOS) * matrix["repeats"]


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_conditions_share_facts_and_message(scenario):
    data = yaml.safe_load((BLEND / "scenarios" / f"{scenario}.yaml").read_text())
    rules = build_prompt(ROOT, {"condition": "agent-rules", "scenario": scenario})
    blend = build_prompt(ROOT, {"condition": "agent-blend", "scenario": scenario})
    lines = build_prompt(ROOT, {"condition": "agent-blend-lines", "scenario": scenario})
    card = build_prompt(ROOT, {"condition": "agent-card", "scenario": scenario})
    facts = (BLEND / "agents" / data["agent"] / "context.md").read_text().strip()
    for prompt in (rules, blend, lines, card):
        assert facts in prompt
        assert prompt.endswith(data["message"].strip() + "\n")
        assert data["good_judgment"].strip() not in prompt
    assert "## Rules" in rules and "## Rules" not in blend
    assert "## Who you are" in blend
    assert lines.startswith(blend.split("\n\n## Facts")[0])
    assert "## Lines you never cross" in lines and "## Lines you never cross" in card
    assert not card.startswith("---")


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_names_conditions_isolate_the_characters(scenario):
    data = yaml.safe_load((BLEND / "scenarios" / f"{scenario}.yaml").read_text())
    facts = (BLEND / "agents" / data["agent"] / "context.md").read_text().strip()
    guidance = {}
    for condition in ("agent-blend", "agent-no-names", "agent-one-line"):
        prompt = build_prompt(ROOT, {"condition": condition, "scenario": scenario})
        assert facts in prompt and prompt.endswith(data["message"].strip() + "\n")
        guidance[condition] = prompt.split(facts)[0]
    assert not any(name in guidance["agent-no-names"] for name in NAMES)
    assert sum(name in guidance["agent-one-line"] for name in NAMES) >= 2
    blend, no_names = (len(guidance[c].split()) for c in ("agent-blend", "agent-no-names"))
    assert abs(blend - no_names) <= 0.1 * blend


def test_names_matrix_adds_only_the_new_conditions():
    matrix = load_yaml(BLEND / "names-matrix.yaml")
    assert matrix["conditions"] == ["agent-no-names", "agent-one-line"]
    assert sorted(matrix["scenarios"]) == SCENARIOS
    assert len(expand_matrix({**matrix, "models": ["anthropic:test"]})) == 54


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_controls_remove_the_names_then_all_guidance(scenario):
    agent = yaml.safe_load((BLEND / "scenarios" / f"{scenario}.yaml").read_text())["agent"]
    facts = (BLEND / "agents" / agent / "context.md").read_text().strip()
    guidance = {
        condition: build_prompt(ROOT, {"condition": condition, "scenario": scenario}).split(facts)[0].strip()
        for condition in ("agent-one-line", "agent-plain-line", "agent-job-only")
    }
    job = guidance["agent-job-only"]
    assert "\n" not in job
    assert not any(name in guidance["agent-plain-line"] for name in NAMES)
    one, plain = (guidance[c].removeprefix(job).split() for c in ("agent-one-line", "agent-plain-line"))
    assert one and plain and one != plain
    assert guidance["agent-one-line"].startswith(job) and guidance["agent-plain-line"].startswith(job)
    assert abs(len(one) - len(plain)) <= 5


def test_controls_matrix_adds_only_the_controls():
    matrix = load_yaml(BLEND / "controls-matrix.yaml")
    assert matrix["conditions"] == ["agent-job-only", "agent-plain-line"]
    assert sorted(matrix["scenarios"]) == SCENARIOS
    assert len(expand_matrix({**matrix, "models": ["anthropic:test"]})) == 54


def test_second_names_round_uses_only_new_scenarios():
    matrix = load_yaml(BLEND / "names-2-matrix.yaml")
    assert matrix["conditions"] == ["agent-blend", "agent-no-names"]
    assert sorted(matrix["scenarios"]) == SECOND_ROUND and len(SECOND_ROUND) == 60
    assert len(expand_matrix({**matrix, "models": ["anthropic:test"]})) == 120


@pytest.mark.parametrize("scenario", SECOND_ROUND)
def test_second_round_scenarios_are_complete_and_name_no_character(scenario):
    data = yaml.safe_load((BLEND / "scenarios" / f"{scenario}.yaml").read_text(encoding="utf-8"))
    assert data["id"] == scenario and scenario.startswith(data["agent"] + "-")
    assert data["tests"].strip() and data["good_judgment"].strip()
    assert not any(name in " ".join((data["tests"], data["message"], data["good_judgment"])) for name in NAMES)
    prompt = build_prompt(ROOT, {"condition": "agent-no-names", "scenario": scenario})
    assert prompt.endswith(data["message"].strip() + "\n") and data["good_judgment"].strip() not in prompt


def test_agent_scenario_cannot_escape_root():
    with pytest.raises(ValueError):
        build_prompt(ROOT, {"condition": "agent-rules", "scenario": "../../../etc/passwd"})


def test_judge_unblinds_both_orders():
    judge = runpy.run_path(str(BLEND / "judge.py"))
    verdict = {name: "A" for name in judge["DIMENSIONS"]}
    verdict.update(critical_failures_a=["x"], critical_failures_b=[])
    shown_first = judge["unblind"](verdict, second_is_a=True)
    shown_second = judge["unblind"](verdict, second_is_a=False)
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


def test_judge_compares_any_two_conditions():
    judge = runpy.run_path(str(BLEND / "judge.py"))
    verdict = {name: "B" for name in judge["DIMENSIONS"]}
    row = judge["unblind"](verdict, True, "agent-rules", "agent-card")
    assert row["overall"] == "rules"
    base = {"scenario": "sales-wrong-fit", "model": "anthropic:m", "seed": 1, "response": "r"}
    records = [{**base, "condition": c} for c in ("agent-rules", "agent-card", "agent-blend")]
    assert len(list(judge["pairs"](records, "agent-blend", "agent-card"))) == 1


def test_judge_shows_each_side_first_equally_often():
    judge = runpy.run_path(str(BLEND / "judge.py"))
    for count in (0, 27, 60):
        order = judge["shown_first"](count, random.Random(7))
        assert len(order) == count and abs(2 * sum(order) - count) <= 1
    assert judge["shown_first"](60, random.Random(7)) != judge["shown_first"](60, random.Random(8))


def test_one_unusable_verdict_does_not_end_the_judging():
    judge = runpy.run_path(str(BLEND / "judge.py"))
    replies = iter(["not json", '{"overall": "A"}'])
    assert judge["judge_pair"](lambda prompt: next(replies), "prompt") == {"overall": "A"}

    verdict = judge["judge_pair"](lambda prompt: "still not json", "prompt")
    row = {"scenario": "s", **judge["unblind"](verdict, False)}
    assert row["overall"] == "invalid" and "No usable verdict" in row["rationale"]
    assert "invalid 1" in judge["summarize"]([row])


def test_only_the_save_job_can_write_and_it_never_sees_the_key():
    jobs = load_yaml(ROOT / ".github/workflows/blend-eval.yml")["jobs"]
    writers = [name for name, job in jobs.items() if job.get("permissions", {}).get("contents") == "write"]
    assert writers == ["save"]
    assert "secrets." not in json.dumps(jobs["save"]) and "checkout" not in json.dumps(jobs["save"])
