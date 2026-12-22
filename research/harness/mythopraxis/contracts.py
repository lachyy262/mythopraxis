"""Trusted, packaged contracts with offline JSON Schema reference resolution."""
import json
from functools import lru_cache
from importlib.resources import files
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from referencing import Registry
from referencing.exceptions import Unresolvable


def load_contract(name: str) -> dict[str, Any]:
    """Load a contract shipped with the installed harness, not the input tree."""
    return json.loads(files("mythopraxis").joinpath("schemas", name).read_text(encoding="utf-8"))


@lru_cache(maxsize=32)
def _validator(schema_text: str) -> Draft202012Validator:
    """Check a schema once, not once per document. Keyed by content, so an edited schema is checked again."""
    schema = json.loads(schema_text)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker(), registry=Registry())


def validate_instance(instance: Any, schema: dict[str, Any]) -> list[str]:
    """Validate offline; unknown references fail closed without retrieving them."""
    try:
        return sorted(error.message for error in _validator(json.dumps(schema)).iter_errors(instance))
    except Unresolvable:
        return ["schema references an unavailable resource; external retrieval is disabled"]
    except (SchemaError, RecursionError):
        return ["invalid or excessively nested schema or document"]
