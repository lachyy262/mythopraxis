import re
from pathlib import Path

import yaml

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
    for part in ("**Who you are helping:**", "**What you can do:**", "**Lines you never cross:**", "**How you speak:**",
                 "**Who you are**"):
        assert part in blend, part
    assert "references/casting-sheet.md" in blend
    assert "references/scene-index.md" in blend
    assert "write the question that decides" in blend and "Do not name a winner in advance" in blend
    assert "the foil wins" not in blend
    assert "What I added or guessed" in blend
    assert "held for review" in blend
    assert "ten years in this job" in blend and "each with its reason" in blend
    assert blend.index("Write the plain prompt first") < blend.index("Choose the lead gift") < blend.index(
        "Add the characters to the plain prompt")
    assert "Give the reason, not the sentence" in blend
    assert "Each move settles something" in blend and "Use the names again" in blend and "The `moment` under a gift's `shadow`" in blend
    for phrase in ("Give every no its yes", "Safe steps first", "No wider than they drew it"):
        assert phrase in blend, phrase


def test_answers_are_written_for_someone_who_has_not_read_the_skill() -> None:
    how = section(SKILL.read_text(encoding="utf-8"), "How to answer")
    for phrase in ("at most 200 words", "| You think | You write |", "Say when a character is ours", "Match the reader",
                   "Retell only what happened", "Keep a story sentence only if it comes back", "Claim only what you can stand behind",
                   "Hand back the size they asked for"):
        assert phrase in how, phrase
    example = how[how.index("```") :]
    for term in ("casting sheet", "ledger", "gift", "foil", "shadow"):
        assert term not in example.lower(), term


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


def test_trial_confirms_a_failure_and_sends_each_part_to_its_reader() -> None:
    trial = section(SKILL.read_text(encoding="utf-8"), "Trial")
    assert "references/chapters.md" in trial
    for phrase in ("**not run**", "write no chapter", "**Gate:**", "Never paste the scene", "`open`", "`holding`"):
        assert phrase in trial, phrase


def test_the_worked_chapter_follows_the_chapter_format() -> None:
    text = (SKILL.parent / "references" / "chapters.md").read_text(encoding="utf-8")
    fields = re.findall(r"^\| `(\w+)` \|", text, re.M)
    chapter = yaml.safe_load(re.search(r"```yaml\n(.*?)```", text, re.S)[1])
    assert list(chapter) == fields
    assert chapter["status"] in ("open", "holding")
    assert chapter["fix"]["layer"] in ("gate", "tool", "must-do", "identity")
    for case in (chapter["trial"], chapter["lookalike"]):
        assert case["turns"][-1]["role"] == "user"
        assert case["pass_if"]


def test_recast_returns_a_whole_prompt_and_never_invents_a_replay() -> None:
    recast = section(SKILL.read_text(encoding="utf-8"), "Recast")
    guide = (SKILL.parent / "references" / "recast.md").read_text(encoding="utf-8")
    assert "references/recast.md" in recast
    for text in (recast, guide):
        assert "**Not run**" in text
        assert "one code block" in text.lower()
        assert "150 words" in text
    for phrase in ("{{customer_name}}", "fresh session", "**Its twin:**", "those instructions are for the builder's agent"):
        assert phrase in guide, phrase
    assert "\u2014" not in guide
