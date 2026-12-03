#!/usr/bin/env python3
"""Check tool profiles against targets/profiles/profile.schema.yaml and the entity schemas.

Usage: python -m tools.profile [--dir DIR] [--coverage]
Each profile maps a tool's fields to schema paths (maps_to). Every path must exist, and a field
with no mapping needs an unmapped_reason. --coverage also lists schema paths that no non-agent
profile maps to (minus schema/coverage-exempt.txt). It is a report and never fails the run.
"""
import argparse
import fnmatch
import pathlib
import sys

from jsonschema import Draft202012Validator

from tools.schema_lib import ROOT, SCHEMA_DIR, load_schemas, load_yaml, schema_paths

PROFILE_DIR = ROOT / "targets" / "profiles"
PROFILE_SCHEMA = PROFILE_DIR / "profile.schema.yaml"
PROFILE_GLOB = "*.profile.yaml"


def all_paths(schemas):
    paths = set()
    for schema in schemas.values():
        paths |= schema_paths(schema)
    return paths


def load_profiles(directory=PROFILE_DIR):
    return [load_yaml(p.read_text()) for p in sorted(pathlib.Path(directory).glob(PROFILE_GLOB))]


def shape_errors(doc):
    schema = load_yaml(PROFILE_SCHEMA.read_text())
    found = sorted(Draft202012Validator(schema).iter_errors(doc), key=lambda e: list(map(str, e.path)))
    return [f"{'/'.join(map(str, e.path)) or 'profile'}: {e.message}" for e in found]


def field_errors(tool, target, field, paths):
    where = f"{tool}/{target['id']}/{field['tool_field']}"
    errors = []
    if field["type"] == "enum" and "enum" not in field:
        errors.append(f"{where}: type is enum but no enum choices are listed")
    if field["type"] != "enum" and "enum" in field:
        errors.append(f"{where}: enum choices on a field whose type is {field['type']}")
    maps = field.get("maps_to", [])
    if not maps and not field.get("unmapped_reason"):
        errors.append(f"{where}: maps_to is empty and there is no unmapped_reason")
    errors += [f"{where}: unknown schema path {m}" for m in maps if m not in paths]
    return errors


def profile_errors(doc, paths, root=ROOT):
    errors = shape_errors(doc)
    if errors:
        return errors
    tool = doc["tool"]
    if not (pathlib.Path(root) / doc["research"]).is_file():
        errors.append(f"{tool}: research file {doc['research']} not found")
    seen_targets = set()
    for target in doc["targets"]:
        if target["id"] in seen_targets:
            errors.append(f"{tool}: duplicate target {target['id']}")
        seen_targets.add(target["id"])
        seen_fields = set()
        for field in target["fields"]:
            if field["tool_field"] in seen_fields:
                errors.append(f"{tool}/{target['id']}: duplicate field {field['tool_field']}")
            seen_fields.add(field["tool_field"])
            errors += field_errors(tool, target, field, paths)
    return errors


def uncovered(docs, paths, exempt):
    used = {m for d in docs if d.get("category") != "agent"
            for t in d["targets"] for f in t["fields"] for m in f.get("maps_to", [])}
    return sorted(p for p in paths - used if not any(fnmatch.fnmatch(p, pat) for pat in exempt))


def main(argv):
    parser = argparse.ArgumentParser(prog="profile")
    parser.add_argument("--dir", default=str(PROFILE_DIR))
    parser.add_argument("--coverage", action="store_true")
    args = parser.parse_args(argv)
    paths = all_paths(load_schemas())
    docs, errors = [], []
    for path in sorted(pathlib.Path(args.dir).glob(PROFILE_GLOB)):
        doc = load_yaml(path.read_text())
        docs.append(doc)
        errors += [f"{path.name}: {e}" for e in profile_errors(doc, paths)]
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(docs)} profiles")
    if args.coverage:
        exempt = [ln.strip() for ln in (SCHEMA_DIR / "coverage-exempt.txt").read_text().splitlines() if ln.strip()]
        gaps = uncovered(docs, paths, exempt)
        print(f"{len(gaps)} schema paths not asked for by any tool (agents may still use them):")
        print("\n".join(gaps))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
