import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SVG = "{http://www.w3.org/2000/svg}"


def readme_images() -> list[tuple[str, str]]:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    return re.findall(r'<img src="([^"]+)"[^>]* alt="([^"]*)"', readme)


def test_readme_pictures_tell_the_story_without_being_seen() -> None:
    images = readme_images()
    assert images
    assert (ROOT / "README.md").read_text(encoding="utf-8").count("<img") == len(images)
    for source, alt in images:
        root = ET.parse(ROOT / source).getroot()
        assert root.findtext(f"{SVG}title"), source
        assert root.findtext(f"{SVG}desc"), source
        assert len(alt) > 60, source


def test_readme_pictures_render_the_same_everywhere() -> None:
    for source, _ in readme_images():
        path = ROOT / source
        text = path.read_text(encoding="utf-8")
        root = ET.parse(path).getroot()
        tags = {element.tag for element in root.iter()}
        assert path.stat().st_size < 100_000, source
        # GitHub shows these as images: no scripts, no outside files, no fonts the reader may lack.
        assert not tags & {f"{SVG}script", f"{SVG}image", f"{SVG}text", f"{SVG}foreignObject"}, source
        assert "http" not in text.replace("http://www.w3.org/2000/svg", ""), source
        assert "prefers-reduced-motion" in text, source


def test_concept_map_has_accessible_metadata() -> None:
    concept_map = ROOT / "assets" / "readme" / "character-under-pressure.svg"
    root = ET.parse(concept_map).getroot()
    namespace = {"svg": "http://www.w3.org/2000/svg"}
    title = root.find("svg:title", namespace)
    description = root.find("svg:desc", namespace)
    assert title is not None and title.text == "A Map of Character Under Pressure"
    assert description is not None and "Assistant anchor" in (description.text or "")
