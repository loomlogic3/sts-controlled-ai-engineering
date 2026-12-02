#!/usr/bin/env python3
"""Validate OKCI command records against the authoritative schema."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import jsonschema
import yaml


ROOT = Path(__file__).resolve().parent
DEFAULT_SCHEMA = ROOT / "schema" / "command-record.schema.json"


def validate_record(record_path: Path, schema_path: Path = DEFAULT_SCHEMA) -> list[str]:
    """Validate a single OKCI YAML/JSON record against the JSON schema."""
    errors: list[str] = []
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except Exception as e:
        return [f"Failed to load schema {schema_path}: {e}"]

    try:
        content = record_path.read_text(encoding="utf-8")
        if record_path.suffix in (".yaml", ".yml"):
            data = yaml.safe_load(content)
        else:
            data = json.loads(content)
    except Exception as e:
        return [f"Failed to parse record {record_path}: {e}"]

    validator = jsonschema.Draft7Validator(schema)
    validation_errors = list(validator.iter_errors(data))
    for err in validation_errors:
        path_str = " -> ".join(str(p) for p in err.path) if err.path else "root"
        errors.append(f"{record_path}: [{path_str}] {err.message}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate OKCI command records.")
    parser.add_argument(
        "records",
        nargs="*",
        type=Path,
        default=[ROOT / "registry-template.yaml"],
        help="Path to OKCI command record YAML/JSON files to validate",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=DEFAULT_SCHEMA,
        help="Path to JSON schema file",
    )
    args = parser.parse_args()

    all_errors: list[str] = []
    checked = 0

    for path in args.records:
        if not path.exists():
            print(f"Error: Record path {path} does not exist.", file=sys.stderr)
            return 1
        errors = validate_record(path, args.schema)
        checked += 1
        if errors:
            for err in errors:
                print(err, file=sys.stderr)
            all_errors.extend(errors)

    if all_errors:
        print(f"OKCI validation failed: {len(all_errors)} error(s) found across {checked} record(s).", file=sys.stderr)
        return 1

    print(f"OKCI validation passed: {checked} record(s) checked successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
