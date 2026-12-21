import importlib.util
import json
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "research/pilots/visible-character"
REFERENCES = ROOT / "skills/mythopraxis/references"


def _load(name):
    spec = importlib.util.spec_from_file_location(f"visible_character_{name}", PILOT / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


score = _load("score")
COMPANIONS = yaml.safe_load((PILOT / "companions.yaml").read_text(encoding="utf-8"))


def test_chance_of_a_perfect_reader_is_one_in_six_per_set():
    assert score.chance_of_at_least(3, sets=1) == pytest.approx(1 / 6)
    assert score.chance_of_at_least(18, sets=6) == pytest.approx((1 / 6) ** 6)
    assert score.chance_of_at_least(0, sets=6) == pytest.approx(1)


def test_chance_average_is_one_right_per_set():
    average = sum(score.chance_of_at_least(k, sets=6) for k in range(1, 19))
    assert average == pytest.approx(6)


def test_count_right_compares_each_letter_with_the_key():
    key = {"s1": {"A": "road", "B": "tale", "C": "test"}}
    answers = {"s1": {"A": "road", "B": "test", "C": "tale"}}
    assert score.count_right(answers, key) == 1


def test_an_answer_that_is_not_a_full_matching_is_rejected():
    key = {"s1": {"A": "road", "B": "tale", "C": "test"}}
    with pytest.raises(ValueError):
        score.count_right({"s1": {"A": "road", "B": "road", "C": "test"}}, key)


def test_companions_use_cleared_cards_and_a_checks_pair():
    pairs = {p["id"]: p for p in yaml.safe_load((REFERENCES / "pairings.yaml").read_text(encoding="utf-8"))["pairs"]}
    for companion in COMPANIONS["companions"]:
        pair = pairs[companion["pairing"]]
        assert (pair["kind"], pair["from"], pair["to"]) == ("checks", companion["foil"], companion["gift"])
        for gift in (companion["gift"], companion["foil"]):
            card_id, gift_id = gift.split(".")
            card = yaml.safe_load((REFERENCES / "characters" / f"{card_id}.yaml").read_text(encoding="utf-8"))
            assert card["review_status"] == "cleared"
            assert gift_id in {g["id"] for g in card["gifts"]}


def test_published_tables_match_the_stored_answers():
    results = json.loads((PILOT / "results/results.json").read_text(encoding="utf-8"))
    readme = (PILOT / "README.md").read_text(encoding="utf-8")
    assert score.table(results) in readme
    assert score.feel_table(results) in readme
