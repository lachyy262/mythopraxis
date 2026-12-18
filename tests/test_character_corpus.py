import shutil
from pathlib import Path

import pytest
import yaml

from mythopraxis.characters import (
    BLENDS,
    CARDS,
    FLAGGED,
    PAIRINGS,
    check_characters,
    load_blends,
    load_cards,
    load_pairs,
    render_index,
)

ROOT = Path(__file__).resolve().parents[1]
ORIGINALS = {
    "advocate-at-the-door", "harbor-keeper", "honest-mirror",
    "lantern-bearer", "patient-craftsperson", "thread-bearer",
}


@pytest.fixture
def corpus(tmp_path: Path) -> Path:
    """A private copy of the corpus that a test may damage."""
    root = tmp_path / "repo"
    shutil.copytree(ROOT / "skills", root / "skills")
    return root


def rewrite(path: Path, change) -> None:
    document = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(document)
    path.write_text(yaml.safe_dump(document, sort_keys=False, allow_unicode=True), encoding="utf-8")


def test_the_shipped_corpus_has_no_problems() -> None:
    assert check_characters(ROOT) == []


def test_the_corpus_holds_the_six_originals_and_at_least_forty_more() -> None:
    cards = load_cards(ROOT)
    assert ORIGINALS <= set(cards)
    for card_id in ORIGINALS:
        assert cards[card_id]["kind"] == "original"
        assert cards[card_id]["exemplar"] == card_id
    assert len(set(cards) - ORIGINALS) >= 40


def test_every_card_is_our_own_wording_with_a_cited_source() -> None:
    for card in load_cards(ROOT).values():
        assert card["rights_status"] == "original"
        assert card["sources"]
        for source in card["sources"]:
            assert source["url"].startswith("https://")


def test_living_traditions_and_real_people_carry_a_care_note() -> None:
    cards = load_cards(ROOT)
    flagged = {card_id for card_id, card in cards.items() if card["review_status"] == FLAGGED}
    assert flagged == {"anansi", "hanuman", "solomon", "sun-wukong"}
    for card in cards.values():
        if card["review_status"] == FLAGGED or card["kind"] == "history":
            assert card["care"].strip()


def name_words(card: dict) -> list[str]:
    return [word.lower() for word in card["name"].split() if len(word) > 3]


def test_every_gift_line_names_its_character() -> None:
    for card in load_cards(ROOT).values():
        if card["kind"] == "original":
            continue
        for gift in card["gifts"]:
            assert any(word in gift["line"].lower() for word in name_words(card)), (card["id"], gift["id"])


def test_every_ready_card_has_a_foil_that_checks_it() -> None:
    """A card nobody checks cannot lead a blend, because blend aims the foil at the lead's shadow."""
    cards = load_cards(ROOT)
    checked = {pair["to"].split(".")[0] for pair in load_pairs(ROOT) if pair["kind"] == "checks"}
    for card_id, card in cards.items():
        if card["review_status"] == FLAGGED or card.get("cautionary"):
            continue
        assert card_id in checked, card_id


def test_worked_blends_cover_sales_support_and_code_review() -> None:
    blends = load_blends(ROOT)
    assert set(blends) == {"sales-assistant", "support-assistant", "code-reviewer"}
    cards = load_cards(ROOT)
    for blend_id, blend in blends.items():
        prompt = (ROOT / BLENDS / f"{blend_id}.md").read_text(encoding="utf-8")
        for heading in ("## Who you are", "## What you can do", "## Lines you never cross", "## How you speak"):
            assert heading in prompt, (blend_id, heading)
        assert "\u2014" not in prompt
        lead = next(trait["gift"] for trait in blend["traits"] if trait["role"] == "lead")
        card_id, gift_id = lead.split(".")
        lead_gift = next(gift for gift in cards[card_id]["gifts"] if gift["id"] == gift_id)
        assert lead_gift["line"] in prompt, (blend_id, lead)
        assert lead_gift["shadow"]["name"] in prompt, (blend_id, lead)
        for ref in [*(trait["gift"] for trait in blend["traits"]), blend["foil"]["gift"], *blend.get("warnings", [])]:
            card = cards[ref.split(".")[0]]
            if card["kind"] != "original":
                assert any(word in prompt.lower() for word in name_words(card)), (blend_id, ref)


def test_a_foil_without_a_pairing_is_reported(corpus: Path) -> None:
    rewrite(
        corpus / CARDS / "odysseus.yaml",
        lambda card: card["foils"].append({"id": "watson", "why": "A steady companion for a restless captain."}),
    )
    assert any("foil watson has no entry in the pairing map" in error for error in check_characters(corpus))


def test_a_ready_card_cannot_lean_on_a_card_awaiting_review(corpus: Path) -> None:
    rewrite(
        corpus / CARDS / "odysseus.yaml",
        lambda card: card["foils"].append({"id": "anansi", "why": "Two tricksters who settle things by wit."}),
    )
    assert any("foil anansi is still waiting for review" in error for error in check_characters(corpus))


def test_a_pairing_to_a_missing_gift_is_reported(corpus: Path) -> None:
    def change(document):
        document["pairs"][0]["to"] = "advocate-at-the-door.no-such-gift"

    rewrite(corpus / PAIRINGS, change)
    assert any("unknown gift advocate-at-the-door.no-such-gift" in error for error in check_characters(corpus))


def test_a_blend_whose_foil_does_not_answer_its_lead_is_reported(corpus: Path) -> None:
    def change(blend):
        blend["foil"]["gift"] = "watson.steady-company"

    rewrite(corpus / BLENDS / "sales-assistant.yaml", change)
    errors = check_characters(corpus)
    assert any("no entry where watson.steady-company checks odysseus.persistence" in error for error in errors)


def test_a_blend_needs_exactly_one_lead(corpus: Path) -> None:
    def change(blend):
        for trait in blend["traits"]:
            trait["role"] = "lead"

    rewrite(corpus / BLENDS / "sales-assistant.yaml", change)
    assert any("exactly one lead trait" in error for error in check_characters(corpus))


def test_a_blend_cannot_use_a_card_awaiting_review(corpus: Path) -> None:
    def change(blend):
        blend["traits"][1]["gift"] = "anansi.wit-over-strength"

    rewrite(corpus / BLENDS / "sales-assistant.yaml", change)
    assert any("still waiting for review" in error for error in check_characters(corpus))


def test_the_corpus_index_is_current() -> None:
    index = (ROOT / "docs" / "corpus.md").read_text(encoding="utf-8")
    assert index == render_index(ROOT), "run: python -m mythopraxis.characters > docs/corpus.md"
