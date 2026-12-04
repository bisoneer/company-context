#!/usr/bin/env python3
"""Report how complete a vault is, by tier and by role.

Usage: python -m tools.completeness <vault> [--tier core|recommended|advanced] [--strict]
Always exits 0 unless --strict is set. With --strict it exits 1 when any entity up to and
including --tier has no live record, or any record there is missing a core field.
"""
import argparse
import pathlib
import sys

from tools.manifest import TIERS, load_manifest
from tools.schema_lib import load_schemas, parse_note, vault_notes


def filled(value):
    return value not in (None, "", [], {})


def read_records(vault, schemas):
    """Every parsable, non-deprecated record as (relative path, data)."""
    vault = pathlib.Path(vault)
    records = []
    for path in vault_notes(vault):
        if path.name == "README.md":
            continue
        data, _ = parse_note(path)
        if isinstance(data, dict) and data.get("type") in schemas and data.get("status") != "deprecated":
            records.append((str(path.relative_to(vault)), data))
    return records


def completeness(vault, schemas, manifest):
    if (pathlib.Path(vault) / "context.yaml").exists():
        manifest = load_manifest(vault)
    records = read_records(vault, schemas)
    present = {data["type"] for _, data in records}
    tiers = {}
    for tier in TIERS:
        names = [e["name"] for e in manifest["entities"] if e["tier"] == tier]
        covered = [n for n in names if n in present]
        tiers[tier] = {"covered": len(covered), "total": len(names),
                       "percent": 100 * len(covered) // len(names) if names else 100,
                       "missing": [n for n in names if n not in present]}
    roles = {}
    for role in manifest["roles"]:
        owned = [n for n in role["owns"] if n in schemas]
        roles[role["id"]] = {"covered": sum(n in present for n in owned), "total": len(owned),
                             "missing": [n for n in owned if n not in present]}
    missing_fields = []
    for rel, data in records:
        for key, prop in schemas[data["type"]]["properties"].items():
            if prop.get("x-tier") == "core" and not filled(data.get(key)):
                missing_fields.append(f"{rel}: {key}")
    return {"tiers": tiers, "roles": roles, "missing_core_fields": missing_fields}


def format_report(report):
    lines = ["Tiers"]
    for tier, info in report["tiers"].items():
        gap = f"  missing: {', '.join(info['missing'])}" if info["missing"] else ""
        lines.append(f"  {tier}: {info['covered']}/{info['total']} ({info['percent']}%){gap}")
    lines.append("Roles")
    for role, info in report["roles"].items():
        gap = f"  missing: {', '.join(info['missing'])}" if info["missing"] else ""
        lines.append(f"  {role}: {info['covered']}/{info['total']}{gap}")
    if report["missing_core_fields"]:
        lines.append("Missing core fields")
        lines.extend(f"  {item}" for item in report["missing_core_fields"])
    return "\n".join(lines)


def main(argv):
    parser = argparse.ArgumentParser(prog="completeness")
    parser.add_argument("vault")
    parser.add_argument("--tier", choices=TIERS, default="core")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    report = completeness(args.vault, load_schemas(), load_manifest())
    print(format_report(report))
    if not args.strict:
        return 0
    scope = TIERS[: TIERS.index(args.tier) + 1]
    incomplete = any(report["tiers"][t]["missing"] for t in scope)
    return 1 if incomplete or report["missing_core_fields"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
