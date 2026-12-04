#!/usr/bin/env python3
"""Derive what one tool needs from a vault, using the tool's profile.

Usage: python -m tools.derive <vault> <tool> [--target ID] [--format json|text]
                              [--include-drafts] [--include-internal] [--strict]
For each profile field it collects the values the mapped schema paths hold, tagged with the
record they came from. It does no rewording: shaping prose for the tool is the skill's job.
By default only approved or live public records are used, minus any private_fields. Deprecated
records are never used. Exit 0 unless --strict and a required field is empty or a value
breaks a limit. Exit 2 on an unknown tool or target.
"""
import argparse
import json
import pathlib
import sys

from tools.check_sources import read_all
from tools.profile import PROFILE_DIR, PROFILE_GLOB
from tools.schema_lib import load_schemas, load_yaml

USABLE = {"approved", "live"}
DRAFT = {"draft", "in-review"}


def extract(data, path):
    """Values at a dotted path. A segment ending in [] walks a list."""
    nodes = [data]
    for part in path.split("."):
        walk = part.endswith("[]")
        key = part[:-2] if walk else part
        nxt = []
        for node in nodes:
            value = node.get(key) if isinstance(node, dict) else None
            if value in (None, "", [], {}):
                continue
            nxt += value if walk and isinstance(value, list) else [value]
        nodes = nxt
    return [n for n in nodes if n not in (None, "", [], {})]


def load_profile(name, directory=PROFILE_DIR):
    """Find a profile by file stem (acme) or tool name (Acme), ignoring case."""
    wanted = name.lower()
    for path in sorted(pathlib.Path(directory).glob(PROFILE_GLOB)):
        doc = load_yaml(path.read_text())
        if wanted in (path.name.removesuffix(PROFILE_GLOB[1:]).lower(), doc["tool"].lower()):
            return doc
    raise ValueError(f"no profile for {name}")


def hold_reason(data, include_drafts, include_internal):
    status = data.get("status")
    if status == "deprecated":
        return "status deprecated"
    if status not in USABLE and not (include_drafts and status in DRAFT):
        return f"status {status}"
    visibility = data.get("visibility") or "public"
    if visibility != "public" and not include_internal:
        return f"visibility {visibility}"
    return None


def public_view(data, include_internal=False):
    """The record as an outside reader may see it: private_fields removed, and the marker too."""
    if include_internal:
        return data
    hidden = set(data.get("private_fields") or [])
    return {k: v for k, v in data.items() if k not in hidden and k != "private_fields"}


def fit_problems(field, values):
    texts = [str(v["value"]) for v in values]
    limit = field.get("limit", {})
    problems = []
    joined = "\n".join(texts)
    if "max_chars" in limit and len(joined) > limit["max_chars"]:
        problems.append(f"{len(joined)} characters, limit is {limit['max_chars']}")
    if "max_bytes" in limit and len(joined.encode()) > limit["max_bytes"]:
        problems.append(f"{len(joined.encode())} bytes, limit is {limit['max_bytes']}")
    if "max_items" in limit and len(texts) > limit["max_items"]:
        problems.append(f"{len(texts)} items, limit is {limit['max_items']}")
    if "enum" in field:
        problems += [f"'{t}' is not one of {', '.join(field['enum'])}" for t in texts if t not in field["enum"]]
    return problems


def derive(vault, profile, schemas, target=None, include_drafts=False, include_internal=False):
    targets = [t for t in profile["targets"] if target in (None, t["id"])]
    if target and not targets:
        raise ValueError(f"no target {target} in {profile['tool']}")
    records = read_all(vault, schemas)
    wanted = {m.split(".")[0] for t in targets for f in t["fields"] for m in f.get("maps_to", [])}
    held, usable = {}, []
    for _, data in records:
        if data["type"] not in wanted:
            continue
        reason = hold_reason(data, include_drafts, include_internal)
        if reason:
            held[(data["type"], data["id"])] = reason
        else:
            usable.append(public_view(data, include_internal))
    gaps = {"required": [], "optional": []}
    problems = []
    out_targets = []
    for t in targets:
        fields = []
        for f in t["fields"]:
            where = f"{t['id']}/{f['tool_field']}"
            values = [{"path": m, "record": d["id"], "value": v}
                      for m in f.get("maps_to", []) for d in usable if d["type"] == m.split(".")[0]
                      for v in extract(d, m.split(".", 1)[1])]
            if not f.get("maps_to"):
                status = "unmapped"
            elif values:
                status = "filled"
            else:
                status = "empty"
                gaps["required" if f["required"] else "optional"].append(where)
            found = fit_problems(f, values)
            problems += [f"{where}: {p}" for p in found]
            fields.append({"tool_field": f["tool_field"], "where": f["where"], "type": f["type"],
                           "required": f["required"], "status": status, "values": values, "problems": found})
        out_targets.append({"id": t["id"], "kind": t["kind"], "write_mode": t["write_mode"], "fields": fields})
    return {"tool": profile["tool"], "category": profile["category"],
            "filters": {"include_drafts": include_drafts, "include_internal": include_internal},
            "targets": out_targets, "gaps": gaps, "problems": problems,
            "held_back": [{"record": f"{t}:{i}", "reason": r} for (t, i), r in sorted(held.items())]}


def render_text(out):
    lines = []
    for t in out["targets"]:
        lines.append(f"{out['tool']} / {t['id']} ({t['write_mode']})")
        for f in t["fields"]:
            mark = "*" if f["required"] else " "
            lines.append(f"  {mark} {f['tool_field']}: {f['status']}, {len(f['values'])} values")
            lines += [f"      problem: {p}" for p in f["problems"]]
    lines += [f"held back: {h['record']} ({h['reason']})" for h in out["held_back"]]
    return "\n".join(lines)


def main(argv):
    parser = argparse.ArgumentParser(prog="derive")
    parser.add_argument("vault")
    parser.add_argument("tool")
    parser.add_argument("--target")
    parser.add_argument("--profiles", default=str(PROFILE_DIR), help="folder holding <tool>.profile.yaml files")
    parser.add_argument("--format", choices=["json", "text"], default="json")
    parser.add_argument("--include-drafts", action="store_true")
    parser.add_argument("--include-internal", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    try:
        out = derive(args.vault, load_profile(args.tool, args.profiles), load_schemas(), args.target,
                     args.include_drafts, args.include_internal)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2) if args.format == "json" else render_text(out))
    return 1 if args.strict and (out["gaps"]["required"] or out["problems"]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
