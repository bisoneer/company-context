#!/usr/bin/env python3
"""Offer answers the vault already holds for fields that are still empty.

Usage: python -m tools.prefill <vault> <entity> <id> [--format json|text]
A field opts in with x-reuse, a list of schema paths. "company.regions[]" copies values from
that path on records of that entity. "<-competitor.offerings[]" offers the id of every record
whose field points at this one. Nothing is written: the agent shows each candidate to the
person and keeps only what they confirm. Deprecated records are never a source. A filled
scalar is left alone. A filled list is topped up with the values it does not have yet.
"""
import argparse
import json
import sys

from tools.check_sources import read_all
from tools.derive import extract
from tools.schema_lib import load_schemas

REVERSE = "<-"


def reuse_specs(schemas):
    """{(entity, field): [entry, ...]} for every field that declares x-reuse."""
    return {(schema["title"], key): prop["x-reuse"]
            for schema in schemas.values() for key, prop in schema.get("properties", {}).items()
            if "x-reuse" in prop}


def offer(candidates, value, record, path, status):
    for c in candidates:
        if c["value"] == value:
            c.setdefault("also_from", []).append(record)
            return
    candidates.append({"value": value, "from": record, "path": path, "status": status})


def gather(entry, entity, rid, records):
    """Candidates one x-reuse entry yields for the record `entity:rid`."""
    candidates = []
    reverse = entry.startswith(REVERSE)
    source, field = entry.removeprefix(REVERSE).split(".", 1)
    for _, data in records:
        if data["type"] != source or data.get("status") == "deprecated":
            continue
        label = f"{source}:{data['id']}"
        if reverse:
            if rid in extract(data, field):
                offer(candidates, data["id"], label, entry.removeprefix(REVERSE), data.get("status"))
        elif source != entity or data["id"] == rid:
            for value in extract(data, field):
                offer(candidates, value, label, f"{source}.{field}", data.get("status"))
    return candidates


def prefill(vault, entity, rid, schemas):
    if entity not in schemas or "x-dir" not in schemas[entity]:
        raise ValueError(f"unknown entity {entity}")
    records = read_all(vault, schemas)
    current = next((d for _, d in records if d["type"] == entity and d["id"] == rid), {})
    out = []
    for (name, field), entries in sorted(reuse_specs(schemas).items()):
        if name != entity:
            continue
        have = current.get(field)
        if have not in (None, "", [], {}) and not isinstance(have, list):
            continue
        held = {str(v) for v in have or []}
        found = []
        for entry in entries:
            for c in gather(entry, entity, rid, records):
                if str(c["value"]) not in held and all(str(c["value"]) != str(f["value"]) for f in found):
                    found.append(c)
        if found:
            out.append({"field": field, "candidates": found})
    return out


def render_text(out):
    lines = [f"{out['entity']}:{out['id']}"]
    for item in out["fields"]:
        lines.append(f"  {item['field']}")
        for c in item["candidates"]:
            more = f" (also {', '.join(c['also_from'])})" if c.get("also_from") else ""
            lines.append(f"    {c['value']}  <- {c['from']} {c['path']}, {c['status']}{more}")
    return "\n".join(lines)


def main(argv):
    parser = argparse.ArgumentParser(prog="prefill")
    parser.add_argument("vault")
    parser.add_argument("entity")
    parser.add_argument("id")
    parser.add_argument("--format", choices=["json", "text"], default="json")
    args = parser.parse_args(argv)
    try:
        fields = prefill(args.vault, args.entity, args.id, load_schemas())
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    out = {"entity": args.entity, "id": args.id, "fields": fields}
    print(json.dumps(out, indent=2) if args.format == "json" else render_text(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
