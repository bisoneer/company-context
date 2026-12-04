#!/usr/bin/env python3
"""Check provenance in a vault.

Usage: python -m tools.check_sources <vault> [--strict]
Errors (always exit 1):
  - a record with origin import cites no source
  - an import_report maps a record that does not cite the report's source
Warnings (exit 1 only with --strict):
  - a source that no record cites
  - an import_report conflict still pending
Run validate_vault first. This tool assumes records parse and references resolve.
"""
import argparse
import pathlib
import sys

from tools.schema_lib import iter_refs, load_schemas, parse_note, vault_notes


def read_all(vault, schemas):
    """Every parsable record as (relative path, data), deprecated ones included."""
    vault = pathlib.Path(vault)
    records = []
    for path in vault_notes(vault):
        if path.name == "README.md":
            continue
        data, _ = parse_note(path)
        if isinstance(data, dict) and data.get("type") in schemas:
            records.append((str(path.relative_to(vault)), data))
    return records


def cited_sources(data, schema):
    return {ref for target, ref in iter_refs(schema, data, schema) if target == "source"}


def check_sources(vault, schemas):
    """Return (errors, warnings)."""
    records = read_all(vault, schemas)
    cites = {(d["type"], d["id"]): cited_sources(d, schemas[d["type"]]) for _, d in records}
    errors, warnings = [], []
    for rel, data in records:
        if data.get("origin") == "import" and not data.get("sources"):
            errors.append(f"{rel}: origin is import but no sources")
        if data["type"] != "import_report":
            continue
        for item in data.get("mapped") or []:
            key = (item["type"], item["id"])
            if key in cites and data["source"] not in cites[key]:
                errors.append(f"{rel}: mapped {item['type']}:{item['id']} does not cite {data['source']}")
        for item in data.get("conflicts") or []:
            if item["resolution"] == "pending":
                warnings.append(f"{rel}: pending conflict on {item['type']}:{item['id']}")
    used = set().union(*cites.values()) if cites else set()
    for rel, data in records:
        if data["type"] == "source" and data["id"] not in used:
            warnings.append(f"{rel}: no record cites this source")
    return errors, warnings


def main(argv):
    parser = argparse.ArgumentParser(prog="check_sources")
    parser.add_argument("vault")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    errors, warnings = check_sources(args.vault, load_schemas())
    for line in errors:
        print(f"error: {line}")
    for line in warnings:
        print(f"warning: {line}")
    return 1 if errors or (warnings and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
