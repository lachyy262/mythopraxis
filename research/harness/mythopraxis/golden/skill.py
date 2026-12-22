"""Assemble the skill under test into one system prompt, with a fingerprint of what went in."""
import hashlib
from pathlib import Path
from typing import Any

import yaml

CHARACTERS = Path("skills/mythopraxis/references/characters")
PREAMBLE = """You are Claude with the Mythopraxis skill installed. The person has asked for help, and the skill applies.
Follow the skill's instructions below to answer them. The reference files the skill mentions are included after it
where they exist. Answer the person directly, in the form the skill asks for."""


def original_characters(root: Path) -> dict[str, str]:
    """Name and story of every character Mythopraxis wrote itself, so the judge does not call them invented."""
    cards = [yaml.safe_load(path.read_text(encoding="utf-8")) for path in sorted((root / CHARACTERS).glob("*.yaml"))]
    return {card["name"]: card["story"] for card in cards if card.get("kind") == "original"}


def build_skill_system(root: Path, settings: dict[str, Any]) -> tuple[str, str, list[str]]:
    """Return (system prompt, short fingerprint, files used)."""
    root = root.resolve()
    entry = (root / settings["entry"]).resolve()
    if root not in entry.parents:
        raise ValueError("skill entry must be inside the repository")
    files = [entry]
    for pattern in settings.get("include", []):
        for path in sorted(root.glob(pattern)):
            resolved = path.resolve()
            if path.is_file() and root in resolved.parents and resolved not in files:
                files.append(resolved)
    parts = [PREAMBLE]
    for path in files:
        rel = path.relative_to(root).as_posix()
        parts.append(f"\n\n<file path=\"{rel}\">\n{path.read_text(encoding='utf-8').strip()}\n</file>")
    text = "".join(parts)
    limit = int(settings.get("max_chars", 400000))
    if len(text) > limit:
        raise ValueError(f"skill prompt is {len(text)} characters, over the {limit} limit in config.yaml")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
    return text, digest, [path.relative_to(root).as_posix() for path in files]
