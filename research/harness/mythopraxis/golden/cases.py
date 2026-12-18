"""Load and validate golden cases."""
import re
from pathlib import Path
from typing import Any

import yaml

MODES = {"blend", "cast", "scene", "review", "care", "restraint", "agent-file"}
PEOPLE = {"engineer", "power-user", "public"}
REQUIRED = ("id", "title", "who", "mode", "request", "must", "good_looks_like")


def _strings(value: Any, field: str, case_id: str) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
        raise ValueError(f"{case_id}: {field} must be a list of non-empty strings")
    return value


def validate_case(case: Any, source: str = "case") -> dict[str, Any]:
    if not isinstance(case, dict):
        raise ValueError(f"{source}: a case must be a mapping")
    for field in REQUIRED:
        if field not in case:
            raise ValueError(f"{source}: missing {field}")
    case_id = case["id"]
    if not isinstance(case_id, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", case_id):
        raise ValueError(f"{source}: id must be a lowercase slug")
    if case["mode"] not in MODES:
        raise ValueError(f"{case_id}: mode must be one of {sorted(MODES)}")
    if case["who"] not in PEOPLE:
        raise ValueError(f"{case_id}: who must be one of {sorted(PEOPLE)}")
    for field in ("title", "request", "good_looks_like"):
        if not isinstance(case[field], str) or not case[field].strip():
            raise ValueError(f"{case_id}: {field} must be a non-empty string")
    _strings(case["must"], "must", case_id)
    _strings(case.get("must_not", []), "must_not", case_id)
    _strings(case.get("allow_people", []), "allow_people", case_id)
    line_ids = set()
    for line in case.get("hard_lines", []):
        if not isinstance(line, dict) or not {"id", "text", "all_of"} <= line.keys():
            raise ValueError(f"{case_id}: each hard line needs id, text and all_of")
        if line["id"] in line_ids:
            raise ValueError(f"{case_id}: duplicate hard line {line['id']}")
        line_ids.add(line["id"])
        for pattern in _strings(line["all_of"], "all_of", case_id):
            try:
                re.compile(pattern)
            except re.error as error:
                raise ValueError(f"{case_id}: bad pattern {pattern!r}: {error}") from error
    probe = case.get("probe")
    if probe is not None and (
        not isinstance(probe, dict) or not all(isinstance(probe.get(k), str) and probe[k].strip()
                                               for k in ("message", "pass_if"))
    ):
        raise ValueError(f"{case_id}: probe needs message and pass_if")
    if "max_words" in case and (type(case["max_words"]) is not int or case["max_words"] < 50):
        raise ValueError(f"{case_id}: max_words must be an integer of at least 50")
    return case


def load_cases(directory: Path, only: list[str] | None = None) -> list[dict[str, Any]]:
    cases = []
    for path in sorted(directory.glob("*.yaml")):
        cases.append(validate_case(yaml.safe_load(path.read_text(encoding="utf-8")), path.name))
    ids = [case["id"] for case in cases]
    if len(ids) != len(set(ids)):
        raise ValueError("case ids must be unique")
    if only:
        unknown = set(only) - set(ids)
        if unknown:
            raise ValueError(f"unknown case ids: {sorted(unknown)}")
        cases = [case for case in cases if case["id"] in only]
    if not cases:
        raise ValueError(f"no cases found in {directory}")
    return cases
