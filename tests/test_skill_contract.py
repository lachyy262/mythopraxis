import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "mythopraxis" / "SKILL.md"


def test_skill_teaches_blend_cast_scene_review_and_bounded_rehearsal() -> None:
    text = SKILL.read_text(encoding="utf-8")
    assert "TODO" not in text
    for section in ("## Blend", "## Cast", "## Scene", "## Review"):
        assert section in text
    for word in ("Gift", "Shadow", "Foil"):
        assert f"**{word}:**" in text
    assert "Borrow the trait, not the costume." in text
    assert "bounded first-person rehearsal" in text.lower()
    assert "return fully as the Assistant" in text


def test_skill_description_is_trigger_focused() -> None:
    text = SKILL.read_text(encoding="utf-8")
    assert "description: Use when" in text
    assert "customer support" in text.lower()
    assert "debugging" in text.lower()
    assert "code review" in text.lower()


def section(text: str, heading: str) -> str:
    start = text.index(f"## {heading}\n")
    following = text.find("\n## ", start + 1)
    return text[start:] if following == -1 else text[start:following]


def test_every_file_the_skill_points_to_exists() -> None:
    text = SKILL.read_text(encoding="utf-8")
    targets = re.findall(r"\]\((references/[^)#]+)", text) + re.findall(r"`(references/[^`]+)`", text)
    assert targets
    for target in targets:
        assert (SKILL.parent / target).exists(), target


def test_blend_keeps_levers_steps_and_lines_out_of_the_story() -> None:
    blend = section(SKILL.read_text(encoding="utf-8"), "Blend")
    for pile in ("**can do**", "**must do**", "**never**", "**facts**"):
        assert pile in blend, pile
    for part in ("**Who you are:**", "**What you can do:**", "**Lines you never cross:**", "**How you speak:**"):
        assert part in blend, part
    assert "references/casting-sheet.md" in blend
    assert "references/scene-index.md" in blend
    assert "the foil wins" in blend
    assert "What I added or guessed" in blend
    assert "held for review" in blend


def test_review_has_a_ledger_an_order_and_a_verdict() -> None:
    review = section(SKILL.read_text(encoding="utf-8"), "Review")
    for row in ("| Qualities |", "| Checks |", "| Can do |", "| Must do |", "| Never |", "| Facts |"):
        assert row in review, row
    groups = ("**Lines**", "**Steps and levers**", "**Balance**", "**Costume**", "**Care**")
    positions = [review.find(group) for group in groups]
    assert -1 not in positions and positions == sorted(positions)
    for verdict in ("**Ready**", "**Fix first**", "**Rebuild**"):
        assert verdict in review, verdict
    assert "technical or procedural role" in review
    assert "what to do when it does not know" in review
    assert "smallest patched prompt" in review


def test_the_worked_review_follows_the_review_format() -> None:
    worked = (SKILL.parent / "references" / "reviews" / "code-review-blend.md").read_text(encoding="utf-8")
    assert "**Fix first.**" in worked
    for row in ("| Qualities |", "| Checks |", "| Can do |", "| Must do |", "| Never |", "| Facts |"):
        assert row in worked, row
    for group in ("**Lines**", "**Steps and levers**", "**Balance**", "**Costume**"):
        assert group in worked, group
    assert "\u2014" not in worked
