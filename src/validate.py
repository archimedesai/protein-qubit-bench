"""Validate baseline JSON against the measurement schema."""

from __future__ import annotations

import json
from pathlib import Path
import sys

from jsonschema import Draft7Validator

from metrics import flatten_baselines


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    schema = json.loads((repo_root / "schema" / "measurement_schema.json").read_text())
    baseline = json.loads((repo_root / "data" / "published_baselines.json").read_text())
    records = flatten_baselines(baseline)
    validator = Draft7Validator(schema)
    errors = []
    for i, record in enumerate(records):
        for error in validator.iter_errors(record):
            errors.append((i, error.message, list(error.path)))
    if errors:
        print("validation failed")
        for i, msg, path in errors:
            print(f"record {i} path={path}: {msg}")
        return 1
    print(f"validation ok: {len(records)} measurement records")
    return 0


if __name__ == "__main__":
    sys.exit(main())
