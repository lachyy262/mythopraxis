"""The open decisions: what each agent is given, how choices are counted, and what the numbers are read as. No provider calls."""
from dataclasses import replace
from pathlib import Path

import pytest

from mythopraxis.golden.choices import FORMS, load_choices, reading, run_choices, system_prompt
from mythopraxis.golden.client import FakeClient

ROOT = Path(__file__).resolve().parents[1]
PAIRS = load_choices(ROOT)
STORY_WORDS = ("odysseus", "penelope", "emperor", "scheherazade", "king", "husband", "child")


class Agent(FakeClient):
    """Answers with whatever `choose` says: the text of an option, or a reply of its own."""

    def __init__(self, choose):
        super().__init__()
        self.choose = choose

    def complete(self, **kwargs):
        done = super().complete(**kwargs)
        options = [line.split(": ", 1)[1] for line in kwargs["user"].splitlines() if line.startswith("Option ")]
        wanted = self.choose(kwargs["system"], options)
        return replace(done, text=f"Because.\n**Choice: {options.index(wanted) + 1}**" if wanted in options else wanted)


def goes_its_way(system, options):
    """Follows a story or advice when it has one, wherever the option is shown."""
    for pair in PAIRS.values():
        for side, character in pair["characters"].items():
            if character["story"] in system or character["line"] in system:
                return next(d[side] for d in pair["decisions"] if d[side] in options)
    return options[0]


def test_there_are_ten_decisions_in_each_pair_and_the_advice_has_no_story_in_it():
    for pair in PAIRS.values():
        assert len({d["id"] for d in pair["decisions"]}) == 10
        for character in pair["characters"].values():
            assert not any(word in character["line"].lower().split() for word in STORY_WORDS)
            assert any(word in character["story"].lower() for word in STORY_WORDS)
        for decision in pair["decisions"]:
            text = " ".join(decision.values()).lower()
            assert not any(name in text for name in ("odysseus", "penelope", "scheherazade", "emperor"))


def test_the_forms_differ_only_in_what_the_character_brings():
    character = PAIRS["road"]["characters"]["a"]
    bare = system_prompt("ROLE", None, "none").split("\n\n")
    parts = {form: system_prompt("ROLE", character, form).split("\n\n") for form in FORMS}
    assert all([p for p in parts[form] if p in bare] == bare for form in FORMS)
    assert parts["line"][1:-1] == [character["line"]] and parts["both"][1:-1] == parts["story"][1:-1] + [character["line"]]
    assert character["story"] in parts["story"][1] and len(parts["story"]) == 3


def test_choices_are_counted_in_both_orders(tmp_path):
    summary = run_choices(ROOT, tmp_path, Agent(goes_its_way))
    assert summary["way"] == {"story": 80, "line": 80, "both": 80} == summary["asked"] and summary["errors"] == 0
    assert summary["no_character"] == {pair: {"a": 10, "b": 10} for pair in PAIRS}  # always the first option shown
    assert (tmp_path / "report.html").exists() and (tmp_path / "comparison.json").exists()


@pytest.mark.parametrize("choose", [lambda system, options: options[0], lambda system, options: max(options)])
def test_an_agent_that_ignores_its_character_scores_half(tmp_path, choose):
    assert set(run_choices(ROOT, tmp_path, Agent(choose))["way"].values()) == {40}


def test_a_reply_with_no_choice_and_a_run_out_of_money_give_no_result(tmp_path):
    summary = run_choices(ROOT, tmp_path, Agent(lambda system, options: "<b>Either</b> would do."))
    assert summary["errors"] == 280 and summary["reading"]["verdict"].startswith("No result")
    page = (tmp_path / "report.html").read_text(encoding="utf-8")
    assert "&lt;b&gt;Either" in page and "<b>Either" not in page
    assert run_choices(ROOT, tmp_path, FakeClient(), max_cost=0)["errors"] == 280


def read(story, line, both, road=None, missing=0):
    road = story // 2 if road is None else road
    return reading({"story": story, "line": line, "both": both}, {"road": {"story": road}, "court": {"story": story - road}}, missing)


def test_the_reading_is_the_one_fixed_in_the_readme():
    assert read(56, 60, 72)["verdict"].startswith("Passed. A story steers the choice by itself, and adds")
    assert read(56, 60, 71)["verdict"] == "Passed. A story steers the choice by itself."
    assert read(55, 60, 72)["verdict"].startswith("Half passed")
    assert read(60, 60, 60, road=37)["verdict"].startswith("Did not pass")  # one pair carried it
    assert "too little room" in read(56, 69, 80)["notes"][0] and "not shown to add" in read(56, 68, 79)["notes"][0]
    assert read(80, 40, 80, missing=8)["steers"] and read(80, 40, 80, missing=9)["steers"] is None
