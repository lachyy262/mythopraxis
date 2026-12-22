import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets" / "readme"
SVG = {"svg": "http://www.w3.org/2000/svg"}


@pytest.mark.parametrize("path", sorted(ART.rglob("*.svg")), ids=lambda path: path.stem)
def test_artwork_is_titled_self_contained_and_light(path: Path) -> None:
    source = path.read_text(encoding="utf-8")
    title = ET.fromstring(source).find("svg:title", SVG)
    assert title is not None and title.text
    assert "<script" not in source and "<image" not in source and "@font-face" not in source
    assert path.stat().st_size < 400_000


def test_readme_hero_is_wide() -> None:
    _, _, width, height = map(float, ET.parse(ART / "hero.svg").getroot().attrib["viewBox"].split())
    assert width / height > 1.7


def test_quoted_replies_match_the_recast_trial_run() -> None:
    replies = json.loads((ROOT / "research/pilots/recast/replies.json").read_text(encoding="utf-8"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    spoken = [
        re.sub(r"\n\[transfer_on_call:.*", "", r["reply"], flags=re.DOTALL)
        for r in replies
        if r["agent"] == "voice" and r["moment"] == "hard" and r["arm"] in ("original", "recast")
    ]
    assert len(spoken) == 2
    for page in ("call.svg", "call-phone.svg"):
        desc = ET.parse(ART / page).getroot().find("svg:desc", SVG)
        assert desc is not None and desc.text
        shown = desc.text.replace("\u2019", "'")
        for reply in spoken:
            assert reply in shown
            assert reply in readme


def test_readme_counts_the_characters_we_ship() -> None:
    corpus = (ROOT / "docs/corpus.md").read_text(encoding="utf-8")
    ready = re.search(r"^(\d+) character cards are ready to blend", corpus, re.MULTILINE)
    assert ready is not None
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"{ready[1]} characters, ready to work" in readme
    assert f"[See all {ready[1]}]" in readme


def test_concept_map_has_accessible_metadata() -> None:
    root = ET.parse(ART / "character-under-pressure.svg").getroot()
    title = root.find("svg:title", SVG)
    description = root.find("svg:desc", SVG)
    assert title is not None and title.text == "A Map of Character Under Pressure"
    assert description is not None and "Assistant anchor" in (description.text or "")
