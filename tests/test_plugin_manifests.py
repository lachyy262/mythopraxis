import json
import tomllib
from pathlib import Path

import yaml
from packaging.version import Version

from mythopraxis import __version__

ROOT = Path(__file__).resolve().parents[1]


def test_codex_plugin_points_to_portable_skills() -> None:
    manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert manifest["name"] == "mythopraxis"
    assert manifest["skills"] == "./skills/"
    assert manifest["interface"]["displayName"] == "Mythopraxis"


def test_claude_plugin_has_matching_identity() -> None:
    manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert manifest["name"] == "mythopraxis"
    assert manifest["license"] == "MIT"


def test_claude_marketplace_installs_plugin_from_repository_root() -> None:
    marketplace = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    assert marketplace["name"] == "mythopraxis"
    assert marketplace["plugins"][0]["name"] == "mythopraxis"
    assert marketplace["plugins"][0]["source"] == "./"


def test_every_file_states_the_same_version() -> None:
    def read(name: str) -> str:
        return (ROOT / name).read_text(encoding="utf-8")

    stated = {
        "pyproject.toml": tomllib.loads(read("pyproject.toml"))["project"]["version"],
        "CITATION.cff": yaml.safe_load(read("CITATION.cff"))["version"],
        ".claude-plugin/plugin.json": json.loads(read(".claude-plugin/plugin.json"))["version"],
        ".claude-plugin/marketplace.json": json.loads(read(".claude-plugin/marketplace.json"))["plugins"][0]["version"],
        ".codex-plugin/plugin.json": json.loads(read(".codex-plugin/plugin.json"))["version"],
    }
    assert {name: Version(version) for name, version in stated.items()} == dict.fromkeys(stated, Version(__version__))
