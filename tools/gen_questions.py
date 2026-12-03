#!/usr/bin/env python3
"""Build the question bank (onboarding/questions/context-tier-N/NN-entity.md) from the schemas and context.yaml.

Usage: python -m tools.gen_questions [--out DIR] [--check]
Writes one file per entity, in manifest order. --check writes nothing and exits 1 when the
files on disk differ from what the schemas would produce.
"""
import argparse
import pathlib
import re
import sys

import yaml

from tools.manifest import load_manifest
from tools.sample import gen
from tools.schema_lib import ROOT, load_schemas, record_dir, resolve, tier_dir

GENERATED = re.compile(r"^\d\d-.+\.md$")


def ref_target(node, root):
    node = resolve(node, root)
    if node.get("x-ref"):
        return node["x-ref"]
    if node.get("type") == "array":
        return ref_target(node["items"], root)
    return None


def item_enum(node, root):
    node = resolve(node, root)
    if node.get("type") == "array":
        return resolve(node["items"], root).get("enum")
    return node.get("enum")


def sub_fields(node, root):
    node = resolve(node, root)
    items = resolve(node.get("items", node), root)
    required = set(items.get("required", []))
    return [f"{k}{' (required)' if k in required else ''}" for k in items.get("properties", {})]


def how_to_ask(prop, root):
    kind = prop["kind"]
    choices = item_enum(prop, root)
    if choices:
        lead = "Pick any of" if resolve(prop, root).get("type") == "array" else "Pick one"
        return f"{lead}: {', '.join(choices)}."
    if kind == "reference":
        return f"Give the id of each `{ref_target(prop, root)}` record. Create it first if it does not exist."
    if kind == "structured":
        return "Collect one entry at a time with: " + ", ".join(sub_fields(prop, root)) + "."
    if kind == "citation":
        return "Ask where it is documented. Take a registered source id, a URL or a document name, plus the date and where in it."
    hints = {
        "list": "One item per line. Keep each item whole.",
        "date": "Format YYYY-MM-DD.",
        "number": "A whole number.",
        "prose": "A short paragraph. Prefer the company's own words.",
        "text": "A short phrase.",
    }
    return hints.get(kind, "Ask in plain words.")


def question(key, prop, schema):
    resolved = resolve(prop, schema)
    lines = [f"### `{key}`", ""]
    if key in schema["required"]:
        lines += ["Required.", ""]
    lines.append(f"**Capture:** {prop['description']}")
    lines.append("")
    if "const" in resolved:
        lines += ["**Ask:** Do not ask. The agent sets this.", ""]
    else:
        ask = " ".join(prop["x-ask"].split()) if "x-ask" in prop else how_to_ask(prop, schema)
        lines += [f"**Ask:** {ask}", ""]
        reuse = prop.get("x-reuse")
        if reuse:
            where = ", ".join(f"`{e.removeprefix('<-')}`" + (" (records that point here)" if e.startswith("<-") else "")
                              for e in reuse)
            lines += [f"**Check first:** {where}. If the vault already holds an answer, offer it instead of asking. "
                      "`python -m tools.prefill` lists them.", ""]
    shape = yaml.safe_dump({key: gen(prop, schema)}, sort_keys=False, allow_unicode=True).rstrip()
    lines += ["```yaml", shape, "```", ""]
    return lines


def entity_file(name, schema):
    fields = schema["properties"]
    core = [k for k, p in fields.items() if p["x-tier"] == "core"]
    extended = [k for k in fields if k not in core]
    lines = [f"# {name}", "",
             f"Tier: {schema['x-tier']}. Records live in `{record_dir(schema)}/`, one note per record.", "",
             schema["description"], "",
             f"Required to save a valid record: {', '.join(f'`{k}`' for k in schema['required'])}.", "",
             "## Core fields", ""]
    for key in core:
        lines += question(key, fields[key], schema)
    if extended:
        lines += ["## Extended fields", "", "Ask these only when the person has time or the tool needs them.", ""]
        for key in extended:
            lines += question(key, fields[key], schema)
    return "\n".join(lines).rstrip() + "\n"


def render(schemas, manifest):
    files = {}
    for index, entity in enumerate(manifest["entities"], 1):
        name = entity["name"]
        files[f"{tier_dir(schemas[name])}/{index:02d}-{name.replace('_', '-')}.md"] = entity_file(name, schemas[name])
    return files


def stale(out, files):
    """Problems between the files on disk and the files we would write."""
    out = pathlib.Path(out)
    problems = []
    for name, text in files.items():
        path = out / name
        if not path.exists():
            problems.append(f"missing {name}")
        elif path.read_text() != text:
            problems.append(f"stale {name}")
    for path in sorted(out.rglob("*.md")) if out.exists() else []:
        rel = path.relative_to(out).as_posix()
        if GENERATED.match(path.name) and rel not in files:
            problems.append(f"leftover {rel}")
    return problems


def main(argv):
    parser = argparse.ArgumentParser(prog="gen_questions")
    parser.add_argument("--out", default=str(ROOT / "onboarding" / "questions"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    files = render(load_schemas(), load_manifest())
    problems = stale(args.out, files)
    if args.check:
        for problem in problems:
            print(problem)
        return 1 if problems else 0
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        (out / name).write_text(text)
    for problem in problems:
        if problem.startswith("leftover "):
            (out / problem.split(" ", 1)[1]).unlink()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
