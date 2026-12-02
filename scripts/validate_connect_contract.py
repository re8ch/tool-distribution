#!/usr/bin/env python3
"""Validate the portable connection schema and representative declarations."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    schema = json.loads((ROOT / "schemas/connect.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    examples = sorted((ROOT / "examples/connect").glob("*.json"))
    if len(examples) < 4:
        raise SystemExit("expected OAuth, SSE, normal-login and BYOC examples")
    for path in examples:
        validator.validate(json.loads(path.read_text()))

    unsafe = json.loads((ROOT / "examples/connect/legacy-sse-api-key.json").read_text())
    unsafe["spec"]["authentication"]["secret"] = "inline-secret"
    if not list(validator.iter_errors(unsafe)):
        raise SystemExit("schema accepted inline secret material")

    print(f"connect contract validation passed: {len(examples)} examples")


if __name__ == "__main__":
    main()
