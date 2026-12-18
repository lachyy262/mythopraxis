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
