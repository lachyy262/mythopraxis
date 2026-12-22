import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")


def readme_pictures() -> list[str]:
    return re.findall(r"<picture>.*?</picture>", README, flags=re.DOTALL)


def test_readme_pictures_exist_for_every_theme_and_screen() -> None:
    pictures = readme_pictures()
    assert len(pictures) == README.count("<img ")
    for picture in pictures:
        files = re.findall(r'(?:src|srcset)="([^"]+)"', picture)
        assert all((ROOT / name).read_bytes()[8:12] == b"WEBP" for name in files), files
        assert any("night" in name for name in files), files
        assert any("phone" in name for name in files), files


def test_readme_pictures_are_described_in_words() -> None:
    for picture in readme_pictures():
        alt = re.search(r'alt="([^"]*)"', picture)
        assert alt is not None and len(alt.group(1)) > 60, picture


def test_readme_pictures_stay_light() -> None:
    for name in set(re.findall(r'(?:src|srcset)="([^"]+)"', README)):
        limit = 2_000_000 if "moving" in name else 450_000
        assert (ROOT / name).stat().st_size < limit, name


def test_moving_pictures_come_with_a_still() -> None:
    for name in re.findall(r'srcset="([^"]+-moving\.webp)"', README):
        assert f'srcset="{name.replace("-moving", "")}"' in README, name
    for source in re.findall(r"<source [^>]*-moving[^>]*>", README):
        assert "prefers-reduced-motion: no-preference" in source, source


def test_concept_map_has_accessible_metadata() -> None:
    concept_map = ROOT / "assets" / "readme" / "character-under-pressure.svg"
    root = ET.parse(concept_map).getroot()
    namespace = {"svg": "http://www.w3.org/2000/svg"}
    title = root.find("svg:title", namespace)
    description = root.find("svg:desc", namespace)
    assert title is not None and title.text == "A Map of Character Under Pressure"
    assert description is not None and "Assistant anchor" in (description.text or "")
