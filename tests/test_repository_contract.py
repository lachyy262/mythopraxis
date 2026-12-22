import re
from pathlib import Path

from mythopraxis.contracts import load_contract
from mythopraxis.validation import find_broken_local_links, validate_instance, validate_repository

ROOT = Path(__file__).resolve().parents[1]


def test_repository_contract_is_complete() -> None:
    assert validate_repository(ROOT) == []


def test_readme_has_required_opening_and_no_em_dash() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Use stories to build your agents." in readme
    assert "Borrow the trait, not the costume." in readme
    assert "docs/research.md" in readme
    assert "\u2014" not in readme


def test_initial_library_contains_six_exemplars() -> None:
    exemplars = sorted((ROOT / "skills" / "mythopraxis" / "references" / "exemplars").glob("*.yaml"))
    assert len(exemplars) == 6


def test_schema_validation_reports_the_missing_field() -> None:
    schema = load_contract("intervention.schema.json")
    errors = validate_instance({"id": "incomplete"}, schema)

    assert any("exit_cue" in error for error in errors)


def test_readme_local_links_resolve() -> None:
    assert find_broken_local_links(ROOT / "README.md", ROOT) == []


def test_local_links_in_every_page_resolve() -> None:
    broken = []
    for page in [*ROOT.glob("*.md"), *(p for d in ("docs", "research", "skills") for p in (ROOT / d).rglob("*.md"))]:
        for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
            local = target.split("#", 1)[0]
            if local and not local.startswith(("http://", "https://", "mailto:")) and not (page.parent / local).exists():
                broken.append(f"{page.relative_to(ROOT)}: {target}")
    assert broken == []
