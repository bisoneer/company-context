#!/usr/bin/env python3
"""Check crosswalk/*.yaml against schema/. Usage: python -m tools.check_crosswalk [--coverage]"""
import datetime
import fnmatch
import pathlib
import sys

import yaml

from tools.schema_lib import ROOT, SCHEMA_DIR, load_schemas, schema_paths

KINDS = {"freetext", "form", "list", "file", "prompt-set", "api", "agent-file"}


def all_paths(schemas):
    out = set()
    for s in schemas.values():
        out |= schema_paths(s)
    return out


def check_crosswalk(doc, paths, root=ROOT):
    errs = []
    missing = [k for k in ("tool", "category", "research", "verified", "targets") if k not in doc]
    if missing:
        return [f"missing keys: {', '.join(missing)}"]
    tool = doc["tool"]
    if not (pathlib.Path(root) / doc["research"]).is_file():
        errs.append(f"{tool}: research file {doc['research']} not found")
    try:
        datetime.date.fromisoformat(str(doc["verified"]))
    except ValueError:
        errs.append(f"{tool}: verified must be YYYY-MM-DD")
    for target in doc["targets"]:
        tid = target.get("id", "?")
        if target.get("kind") not in KINDS:
            errs.append(f"{tool}/{tid}: kind must be one of {sorted(KINDS)}")
        for f in target.get("fields", []):
            where = f"{tool}/{tid}/{f.get('tool_field', '?')}"
            maps = f.get("maps_to", [])
            if not maps and not f.get("unmapped_reason"):
                errs.append(f"{where}: maps_to is empty and there is no unmapped_reason")
            errs += [f"{where}: unknown schema path {m}" for m in maps if m not in paths]
    return errs


def uncovered(docs, paths, exempt):
    used = {m for d in docs if d.get("category") != "agent"
            for t in d["targets"] for f in t.get("fields", []) for m in f.get("maps_to", [])}
    return sorted(p for p in paths - used if not any(fnmatch.fnmatch(p, pat) for pat in exempt))


def main(argv):
    paths = all_paths(load_schemas())
    docs, errors = [], []
    for p in sorted((ROOT / "crosswalk").glob("*.yaml")):
        doc = yaml.safe_load(p.read_text())
        docs.append(doc)
        errors += [f"{p.name}: {e}" for e in check_crosswalk(doc, paths)]
    gaps = []
    if "--coverage" in argv:
        exempt_file = SCHEMA_DIR / "coverage-exempt.txt"
        exempt = [ln.strip() for ln in exempt_file.read_text().splitlines() if ln.strip()]
        gaps = uncovered(docs, paths, exempt)
        errors += [f"no tool needs schema path {g}" for g in gaps]
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(docs)} crosswalks, {len(gaps)} uncovered paths")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
