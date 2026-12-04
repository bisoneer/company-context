#!/usr/bin/env python3
"""Build the files one vendor tool needs from a vault, using a profile written for that run.

Usage: python -m tools.transpose paths [--match TEXT]
       python -m tools.transpose validate-profile <profile.yaml>
       python -m tools.transpose scaffold <vault> <profile.yaml> [--out DIR]  (default <vault>/transpose/<tool>) [--target ID] [--refresh]
                                          [--include-drafts] [--include-internal]
       python -m tools.transpose render <dir>
       python -m tools.transpose check <dir>
The profile describes the vendor's fields and maps each to vault schema paths. The agent writes it
from whatever the vendor exposes, so no vendor is built in. Its `research` file is resolved beside
the profile. paths lists the schema paths a profile may map to. validate-profile checks the shape,
the paths and the research file. scaffold validates, runs derive, and writes one <target>.json (the
source of truth), one <target>.md to read and paste from, and a hub note, by default in
<vault>/transpose/<tool>. Every field starts with its vault values as `final`. Reword
`final` to fit the tool, run render, then check. check exits 1 while a required field is empty, a
limit or enum is broken, or a final value has no vault value behind it. Exit 2 on a bad path,
profile or target.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

from tools.derive import derive, fit_problems
from tools.profile import all_paths, profile_errors
from tools.scaffold import hub_name
from tools.schema_lib import inside_vault_records, load_schemas, load_yaml

WRITE_MODES = {
    "paste": "Copy each value into the tool by hand.",
    "api": "Write each value through the tool's API or MCP server.",
    "propose": "The tool proposes the change and a person accepts it.",
    "overwrite": "The tool replaces what it holds with the value.",
}
EMPTY = (None, "", [], {})


def read_profile(path):
    path = pathlib.Path(path)
    if not path.is_file():
        raise ValueError(f"no profile at {path}")
    doc = load_yaml(path.read_text())
    if not isinstance(doc, dict):
        raise ValueError(f"{path} is not a profile")
    problems = profile_errors(doc, all_paths(load_schemas()), path.parent)
    if problems:
        raise ValueError("\n".join(f"profile: {p}" for p in problems))
    return doc


def tool_slug(tool):
    return re.sub(r"[^a-z0-9]+", "-", tool.lower()).strip("-")


def default_out(vault, profile):
    """The vault's own folder for this tool: <vault>/transpose/<tool-slug>."""
    return pathlib.Path(vault) / "transpose" / tool_slug(profile["tool"])


def list_paths(match=None):
    return sorted(p for p in all_paths(load_schemas()) if not match or match.lower() in p.lower())


def start_value(candidates):
    values = [c["value"] for c in candidates]
    if not values:
        return None
    return values[0] if len(values) == 1 else values


def final_values(field):
    final = field["final"]
    if final in EMPTY:
        return []
    return final if isinstance(final, list) else [final]


def build_docs(result, profile, today):
    wanted = {t["id"]: t for t in profile["targets"]}
    docs = []
    for t in result["targets"]:
        source = wanted[t["id"]]
        fields = []
        for f, pf in zip(t["fields"], source["fields"]):
            field = {"tool_field": f["tool_field"], "where": f["where"], "type": f["type"],
                     "required": f["required"], "status": f["status"], "limit": pf.get("limit", {}),
                     "note": pf.get("note", ""), "candidates": f["values"],
                     "final": start_value(f["values"])}
            if "enum" in pf:
                field["enum"] = pf["enum"]
            fields.append(field)
        docs.append({"tool": result["tool"], "target": t["id"], "kind": t["kind"],
                     "write_mode": t["write_mode"], "note": source.get("note", ""),
                     "generated": today, "fields": fields})
    return docs


def doc_errors(doc):
    errors = []
    for f in doc["fields"]:
        where = f"{doc['target']}/{f['tool_field']}"
        final = final_values(f)
        if final and not f["candidates"]:
            errors.append(f"{where}: final value, but the vault holds nothing for it. Add it through intake")
        if f["required"] and f["status"] != "unmapped" and not final:
            errors.append(f"{where}: required and empty")
        errors += [f"{where}: {p}" for p in fit_problems(f, [{"value": v} for v in final])]
    return errors


def fence(text):
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    return "`" * max(3, longest + 1)


def render_value(final):
    if final in EMPTY:
        return None
    lines = final if isinstance(final, list) else [final]
    text = "\n".join(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False) for v in lines)
    ticks = fence(text)
    return f"{ticks}\n{text}\n{ticks}"


def render_doc(doc):
    lines = [f"# {doc['tool']}: {doc['target']}", "",
             f"Write mode: {doc['write_mode']}. {WRITE_MODES.get(doc['write_mode'], '')}".rstrip()]
    if doc["note"]:
        lines += ["", doc["note"]]
    for f in doc["fields"]:
        limits = ", ".join(f"{k} {v}" for k, v in f["limit"].items() if k != "note")
        facts = [f"Where: {f['where']}", f"Type: {f['type']}"]
        if limits:
            facts.append(f"Limit: {limits}")
        if f.get("enum"):
            facts.append("Allowed: " + ", ".join(f["enum"]))
        lines += ["", f"## {f['tool_field']}" + (" (required)" if f["required"] else ""), ". ".join(facts) + "."]
        if f["note"]:
            lines.append(f["note"])
        block = render_value(f["final"])
        if block:
            origin = sorted({f"{c['record']} ({c['path']})" for c in f["candidates"]})
            lines += ["", block, "", "From: " + (", ".join(origin) or "not from the vault")]
        elif f["status"] == "unmapped":
            lines += ["", "Manual: the profile maps nothing here. Fill it in the tool by hand."]
        else:
            lines += ["", "Empty: the vault holds nothing for this. Add it through intake."]
    return "\n".join(lines) + "\n"


def render_readme(docs, held_back, company):
    slug = tool_slug(docs[0]["tool"])
    lines = ["---", "type: hub", "---", f"# {docs[0]['tool']}: values from the {company} context", "",
             f"- Up: [[{hub_name(company, 'transpose')}]]", "",
             "Built by `python -m tools.transpose`. Each target has a `.json` (edit `final` there)",
             "and a `.md` (read and paste from there).", "",
             "| Target | Write mode | Filled | Empty | Manual |", "|---|---|---|---|---|"]
    for d in docs:
        count = {s: sum(1 for f in d["fields"] if f["status"] == s) for s in ("filled", "empty", "unmapped")}
        lines.append(f"| {d['target']} | {d['write_mode']} | {count['filled']} | {count['empty']} | {count['unmapped']} |")
    gaps = [f"{d['target']}/{f['tool_field']}" for d in docs for f in d["fields"]
            if f["required"] and f["status"] == "empty"]
    lines += ["", "## Required fields the vault does not fill", ""]
    lines += [f"- {g}" for g in gaps] or ["None."]
    lines += ["", "## Records held back", ""]
    lines += [f"- {h['record']}: {h['reason']}" for h in held_back] or ["None."]
    lines += ["", "## Order of work", "",
              "1. Reword each `final` to fit its limit. Keep the meaning. Add no fact the vault lacks.",
              "2. `python -m tools.transpose render <this folder>`",
              "3. `python -m tools.transpose check <this folder>` until it exits 0.",
              "4. Load the values by each target's write mode."]
    return "\n".join(lines) + "\n"


def read_docs(out):
    out = pathlib.Path(out)
    paths = sorted(out.glob("*.json")) if out.is_dir() else []
    if not paths:
        raise ValueError(f"no target files in {out}")
    return [json.loads(p.read_text()) for p in paths]


def write_docs(out, docs):
    for d in docs:
        (out / f"{d['target']}.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
        (out / f"{d['target']}.md").write_text(render_doc(d))


def keep_shaped(new, old):
    """Carry `final` over when the vault values are unchanged. Return the fields that had to reset."""
    before = {f["tool_field"]: f for f in old["fields"]}
    reset = []
    for f in new["fields"]:
        was = before.get(f["tool_field"])
        if was is None:
            continue
        if was["candidates"] == f["candidates"]:
            f["final"] = was["final"]
        elif was["final"] != start_value(was["candidates"]):
            reset.append(f"{new['target']}/{f['tool_field']}")
    return reset


def has_targets(out):
    return out.is_dir() and any(out.glob("*.json"))


def scaffold(vault, profile_path, out=None, target=None, include_drafts=False, include_internal=False, refresh=False):
    profile = read_profile(profile_path)
    out = pathlib.Path(out) if out else default_out(vault, profile)
    if out.resolve().is_relative_to(pathlib.Path(vault).resolve()) and inside_vault_records(vault, out):
        raise ValueError(f"{out} is inside the vault, and the validators would read it. Use <vault>/transpose/<tool> or a folder outside it")
    if has_targets(out) and not refresh:
        raise ValueError(f"{out} already holds target files. Use --refresh to update them, or pick a new folder")
    result = derive(vault, profile, load_schemas(), target, include_drafts, include_internal)
    docs = build_docs(result, profile, datetime.date.today().isoformat())
    reset = []
    for d in docs:
        old = out / f"{d['target']}.json"
        if refresh and old.exists():
            reset += keep_shaped(d, json.loads(old.read_text()))
    out.mkdir(parents=True, exist_ok=True)
    write_docs(out, docs)
    company = pathlib.Path(vault).resolve().name
    slug = tool_slug(profile["tool"])
    hub = hub_name(company, f"transpose/{slug}") + ".md"
    (out / hub).write_text(render_readme(read_docs(out), result["held_back"], company))
    return out, result, reset


def main(argv):
    parser = argparse.ArgumentParser(prog="transpose")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("paths").add_argument("--match")
    sub.add_parser("validate-profile").add_argument("profile")
    make = sub.add_parser("scaffold")
    make.add_argument("vault")
    make.add_argument("profile")
    make.add_argument("--out")
    make.add_argument("--target")
    make.add_argument("--refresh", action="store_true")
    make.add_argument("--include-drafts", action="store_true")
    make.add_argument("--include-internal", action="store_true")
    for name in ("render", "check"):
        sub.add_parser(name).add_argument("dir")
    args = parser.parse_args(argv)
    try:
        if args.command == "paths":
            print("\n".join(list_paths(args.match)))
            return 0
        if args.command == "validate-profile":
            read_profile(args.profile)
            print("profile OK")
            return 0
        if args.command == "scaffold":
            out, result, reset = scaffold(args.vault, args.profile, args.out, args.target,
                                          args.include_drafts, args.include_internal, args.refresh)
            print(f"wrote {out}")
            for h in result["held_back"]:
                print(f"held back: {h['record']} ({h['reason']})", file=sys.stderr)
            for r in reset:
                print(f"reset: {r} (the vault values changed, reword it again)", file=sys.stderr)
            return 0
        docs = read_docs(args.dir)
        if args.command == "render":
            write_docs(pathlib.Path(args.dir), docs)
            return 0
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    errors = [e for d in docs for e in doc_errors(d)]
    for e in errors:
        print(f"problem: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
