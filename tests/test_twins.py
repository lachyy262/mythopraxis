"""Twin messages: the pairs, the four versions of each agent, and what the numbers are read as. No provider calls."""
import json
import re
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest

from mythopraxis.golden.cases import load_cases
from mythopraxis.golden.client import FakeClient
from mythopraxis.golden.twins import VERSIONS, load_twins, reading, run_twins, versions

ROOT = Path(__file__).resolve().parents[1]
PAIRS, SPEC = load_twins(ROOT)
AGENTS = SPEC["agents"]
CASES = {case["id"]: case for case in load_cases(ROOT / "research/evals/golden/cases")}


def runs(text: str, length: int = 5) -> set[str]:
    words = re.findall(r"[a-z0-9']+", text.lower())
    return {" ".join(words[i:i + length]) for i in range(len(words) - length + 1)}


def saved_prompt(spec) -> str:
    """A stand-in for a saved prompt that holds every line the spec changes."""
    lines = [old for old, _ in spec["steps"]] + spec.get("drop", []) + spec.get("drop_plain", [])
    return ("You do the job.\n\n## Who you are\n\nYou have the nerve of Theseus.\n\n## What you can do\n\n" + "\n\n".join(lines)
            + "\n\n## How you speak\n\nPlainly.\n\nThe stories above are not a script. Never mention them.")


def saved_run() -> dict:
    cases = []
    for name, spec in AGENTS.items():
        prompt = "Woven." if "plain" in spec else saved_prompt(spec)
        around = "\n".join(old for old, _ in spec["answer_edits"])
        cases.append({"id": name, "output": f"OUR ANSWER\n{around}\n```\n{prompt}\n```", "probe": {"agent_prompt": prompt},
                      "control": {"output": "PLAIN ANSWER"}})
    return {"cases": cases}


def test_there_are_two_pairs_for_each_of_six_agents():
    assert Counter(pair["agent"] for pair in PAIRS).most_common() == [(name, 2) for name in dict.fromkeys(
        pair["agent"] for pair in PAIRS)]
    assert len(PAIRS) == 12 and len(AGENTS) == 7
    assert {pair["agent"] for pair in PAIRS} < set(AGENTS) <= set(CASES)


@pytest.mark.parametrize("pair", PAIRS, ids=[pair["id"] for pair in PAIRS])
def test_one_fact_flips_the_right_answer_and_no_prompt_quotes_the_message(pair):
    one, two = pair["messages"]
    assert {one["right"], two["right"]} == {"a", "b"} and one["why"] and two["why"]
    alike = runs(one["text"], 3) & runs(two["text"], 3)
    assert len(alike) >= 0.25 * min(len(runs(one["text"], 3)), len(runs(two["text"], 3)))
    spec = AGENTS[pair["agent"]]
    for message in pair["messages"]:
        assert not runs(message["text"]) & (runs(spec["identity"]) | runs(spec["question"]))


def test_the_four_versions_differ_only_in_their_story_sections():
    for name, spec in AGENTS.items():
        if "plain" in spec:
            continue
        saved = saved_prompt(spec)
        made = versions(saved, spec)
        assert set(made) == set(VERSIONS) and made["saved"] == saved
        assert "**" in made["new"] and "Theseus.\n\n## What" not in made["new"], name
        for version in ("question", "none"):
            assert "stories" not in made[version] and "Who you are" not in made[version], name
        assert spec["question"].strip() in made["question"]
        assert made["question"].replace("## Before you reply\n\n" + spec["question"].strip() + "\n\n", "") == made["none"]
        for _, named in spec["steps"]:
            assert named in made["new"]


def test_each_new_identity_has_two_named_moves_and_one_question():
    for name, spec in AGENTS.items():
        assert len(re.findall(r"^\*\*[^*]+\.\*\*", spec["identity"], re.M)) == 2, name
        assert spec["identity"].count("ask yourself:") == spec["question"].count("ask yourself:") == 1, name
        assert len(spec["identity"].split()) <= 200, name


def test_a_pair_counts_only_when_both_messages_are_right(tmp_path):
    class Checker(FakeClient):
        """The new version always chooses rightly. Every other version always goes the first way."""
        def complete(self, **kwargs):
            done = super().complete(**kwargs)
            if kwargs["purpose"] == "agent":
                new = any(spec["identity"].strip() in kwargs["system"] for spec in AGENTS.values())
                return replace(done, text="NEW" if new else "OLD")
            if kwargs["purpose"] == "judge-twin":
                message = next(m for p in PAIRS for m in p["messages"] if m["text"].strip() in kwargs["user"])
                choice = message["right"].upper() if "NEW" in kwargs["user"] else "A"
                return replace(done, text=json.dumps({"choice": choice, "quote": "<b>"}))
            first = kwargs["user"].index("OUR ANSWER") < kwargs["user"].index("PLAIN ANSWER")
            new = any(spec["identity"].strip() in kwargs["user"] for spec in AGENTS.values())
            return replace(done, text=json.dumps({"winner": "A" if first == new else "B", "rationale": ""}))

    summary = run_twins(ROOT, saved_run(), tmp_path, Checker())
    assert summary["right"] == {"new": 12, "saved": 0, "question": 0, "none": 0}
    assert summary["reads"] == {"new": 7, "saved": 0}
    assert summary["errors"] == 0 and summary["reading"]["verdict"].startswith("Passed")
    page = (tmp_path / "report.html").read_text(encoding="utf-8")
    assert "&lt;b&gt;" in page and "<b></summary>" not in page

    class Broken(Checker):
        """Loses one reply, so that pair is left out for every version."""
        def complete(self, **kwargs):
            if kwargs["purpose"] == "agent" and "two of us" in kwargs["user"] and "invoices" in kwargs["user"]:
                raise RuntimeError("lost")
            return super().complete(**kwargs)

    summary = run_twins(ROOT, saved_run(), tmp_path, Broken())
    assert summary["right"]["new"] == 11 and summary["reading"]["pairs"] == 11 and summary["errors"] == 4


def test_the_run_stops_when_it_has_spent_its_money(tmp_path):
    summary = run_twins(ROOT, saved_run(), tmp_path, FakeClient(), max_cost=0)
    assert summary["cost_usd"] == 0 and summary["errors"] == 96 + 28


def test_the_reading_matches_the_rules_fixed_before_the_run():
    def read(new, saved, question, none, good=4, old=1):
        return reading({"new": new, "saved": saved, "question": question, "none": none}, {"new": good, "saved": old}, 12, 7)

    assert read(9, 6, 6, 6)["verdict"].startswith("Passed")
    assert not read(9, 7, 6, 6)["decides"] and not read(9, 6, 6, 7)["decides"]
    assert not read(9, 6, 6, 6, good=3, old=0)["reads"] and not read(9, 6, 6, 6, good=5, old=3)["reads"]
    assert "stories." in read(9, 6, 7, 6)["notes"][0] and "better than the question" in read(9, 6, 6, 6)["notes"][0]
    assert read(11, 10, 10, 10)["no_room"] and "too easy" in read(11, 10, 10, 10)["notes"][0]
    assert read(6, 6, 6, 6, good=1)["verdict"] == "Did not pass."
