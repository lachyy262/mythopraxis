import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def canvas_size(path: Path) -> tuple[int, int]:
    """Width and height from the extended header that every WebP with transparency carries."""
    header = path.read_bytes()[:30]
    assert header[:4] == b"RIFF" and header[8:16] == b"WEBPVP8X"
    return int.from_bytes(header[24:27], "little") + 1, int.from_bytes(header[27:30], "little") + 1


def test_readme_pictures_exist_for_both_themes_and_for_reduced_motion() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in ("song", "two-songs"):
        for theme in ("night", "day"):
            for suffix, budget in (("", 4_000_000), ("-still", 300_000)):
                relative = f"assets/readme/{name}-{theme}{suffix}.webp"
                assert relative in readme
                width, height = canvas_size(ROOT / relative)
                assert width / height > 1.7
                assert (ROOT / relative).stat().st_size < budget


def test_concept_map_has_accessible_metadata() -> None:
    concept_map = ROOT / "assets" / "readme" / "character-under-pressure.svg"
    root = ET.parse(concept_map).getroot()
    namespace = {"svg": "http://www.w3.org/2000/svg"}
    title = root.find("svg:title", namespace)
    description = root.find("svg:desc", namespace)
    assert title is not None and title.text == "A Map of Character Under Pressure"
    assert description is not None and "Assistant anchor" in (description.text or "")
