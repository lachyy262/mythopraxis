import struct
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_hero_is_wide_and_under_size_budget() -> None:
    hero = ROOT / "assets" / "readme" / "the-thread-through-the-storm.png"
    with hero.open("rb") as stream:
        assert stream.read(8) == b"\x89PNG\r\n\x1a\n"
        stream.read(8)
        width, height = struct.unpack(">II", stream.read(8))
    assert width / height > 1.7
    assert hero.stat().st_size < 2_500_000


def test_concept_map_has_accessible_metadata() -> None:
    concept_map = ROOT / "assets" / "readme" / "character-under-pressure.svg"
    root = ET.parse(concept_map).getroot()
    namespace = {"svg": "http://www.w3.org/2000/svg"}
    title = root.find("svg:title", namespace)
    description = root.find("svg:desc", namespace)
    assert title is not None and title.text == "A Map of Character Under Pressure"
    assert description is not None and "Assistant anchor" in (description.text or "")


def test_readme_pictures_are_self_contained_and_come_in_light_and_dark() -> None:
    folder = ROOT / "assets" / "readme"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    svg = "{http://www.w3.org/2000/svg}"
    for name in ("machine", "apart", "cast"):
        for theme in ("light", "dark"):
            picture = folder / f"{name}-{theme}.svg"
            assert f"assets/readme/{picture.name}" in readme
            assert picture.stat().st_size < 200_000
            root = ET.parse(picture).getroot()
            assert root.findtext(f"{svg}title") and root.findtext(f"{svg}desc")
            tags = {element.tag for element in root.iter()}
            assert not tags & {f"{svg}text", f"{svg}image", f"{svg}script", f"{svg}foreignObject"}
            links = [value for element in root.iter() for key, value in element.attrib.items() if key.endswith("href")]
            assert all(link.startswith("#") for link in links)


def test_moving_picture_respects_reduced_motion() -> None:
    for theme in ("light", "dark"):
        assert "prefers-reduced-motion:reduce" in (ROOT / "assets" / "readme" / f"machine-{theme}.svg").read_text(encoding="utf-8")
