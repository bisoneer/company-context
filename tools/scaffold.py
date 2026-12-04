#!/usr/bin/env python3
"""Create the empty folder tree for one company's context.

Usage: python -m tools.scaffold <dir>
Makes <dir>/sources/raw, one folder per entity under context-tier-1/2/3, skills/<department>, transpose/
and export/public + export/internal. The folder name is the company slug. Every folder gets a hub
note, <slug>-<folder>.md, that says what goes there and links up and down. The slug is in each
name so several companies can sit in one Obsidian vault and every [[link]] still resolves.
Hubs come from the schema, so the tree always matches the schema. Existing files are kept.
"""
import argparse
import pathlib
import sys

from tools.schema_lib import TIER_NUMBER, load_schemas, record_dir, tier_dir

TOOL_PLACEHOLDER = "transpose/tool-name"
DEPARTMENTS = {
    "sales": "Procedures the sales team follows, for example how to run discovery, qualify a deal or answer a competitor objection. One folder per skill.",
    "marketing": "Procedures the marketing team follows, for example how to write in the company's voice, brief a campaign or review an asset. One folder per skill.",
    "customer-success": "Procedures the customer success team follows, for example how to onboard an account, run a review or handle a renewal. One folder per skill.",
}

FIXED = {
    "sources": ("Raw intake material. `raw/` holds each file exactly as received (PDF, HTML, "
                "export, deck). Next to it, one `src-<id>.md` note per file or link records where "
                "it came from. Records cite these notes in their `sources:` field."),
    "sources/raw": ("The original files, unchanged. Nothing here is read as a record. Write a "
                    "`src-<id>.md` note in `sources/` for each file."),
    "transpose": ("Values fitted to outside tools, one folder per tool, named for the tool. Built "
                  "from this company's records by `python -m tools.transpose scaffold`. Nothing "
                  "here is read as a record."),
    TOOL_PLACEHOLDER: ("Placeholder for one tool's output: a `<target>.json` per target (edit "
                       "`final` there), a `<target>.md` to read and paste from, and a hub note "
                       "with the tally. Replace `tool-name` with the tool, for example `profound`."),
    "skills": ("The procedural part of the company's context: procedures worth sharing across the \
organization, kept as skills. Folders are departments, then one folder per skill. Each skill has a \
`SKILL.md` (a `name`, a `description` that says when to use it, then the steps) and any \
`references/` it needs. A skill points at the records it draws on and never copies them. One that \
draws on internal records or `private_fields` is internal, so keep it out of anything public. \
Departments are the customer acquisition and retention side of the business: sales, marketing and customer success. Support, IT, HR, finance and engineering are out of scope. Nothing here is read as a record."),
    **{f"skills/{d}": text for d, text in DEPARTMENTS.items()},
    "export": ("Finished exports of this company's context. `public/` holds what is cleared for "
               "the public. `internal/` holds an internal-only bundle. Nothing here is read as a "
               "record."),
    "export/public": ("Cleared for the public. `llms.txt`, `ai-instructions.md` and `okf/`, built "
                      "by `python -m tools.exports llms|ai-instructions|okf <vault>`. "
                      "`llms.txt` and `ai-instructions.md` are always public, so they only land here."),
    "export/internal": ("Internal only, never published. `okf/`, built with `python -m "
                        "tools.exports okf <vault> --audience internal`. It adds open questions "
                        "and conflicts that a public bundle leaves out."),
}

TIER_BLURB = {
    1: "Core. The company, who it sells to, and what it sells.",
    2: "Recommended. How the company positions, sounds and competes.",
    3: "Advanced. Evidence, assets, reports and working records.",
}


def hub_name(slug, rel):
    """Hub file name for a folder: <slug>-<folder path>, tier folder dropped from entity paths."""
    parts = [p for p in pathlib.PurePosixPath(rel).parts]
    if len(parts) > 1 and parts[0].startswith("context-tier-"):
        parts = parts[1:]
    return "-".join([slug, *parts]) if parts else f"{slug}-context"


def blurb(text):
    """The whole text when short, else its first sentence."""
    return text if len(text) <= 80 else text.split(". ")[0].rstrip(".") + "."


def folders(schemas):
    """Return {relative folder: (title, description, extra lines)} for a company folder."""
    out = {"": ("Company context", "Everything this company's agents know about it. Records are "
                "markdown notes, one per fact group, grouped by how soon a company needs them.", [])}
    for rel, text in FIXED.items():
        out[rel] = (rel.replace("/", " ").replace("-", " ").capitalize(), text, [])
    for n in sorted(TIER_NUMBER.values()):
        out[f"context-tier-{n}"] = (f"Tier {n}", TIER_BLURB[n], [])
    for name, schema in sorted(schemas.items()):
        if schema.get("x-root"):
            continue
        extra = [f"Record type: `{name}`. One note per record, named `<id>.md`.",
                 f"Format: `schema/{tier_dir(schema)}/{name}.schema.yaml`."]
        out[record_dir(schema)] = (schema["x-dir"].replace("-", " ").capitalize(), schema["description"], extra)
    for d in DEPARTMENTS:
        out[f"skills/{d}"] = (f"{d.replace('-', ' ').capitalize()} skills", *out[f"skills/{d}"][1:])
    out["sources"][2].append("Record type: `source`. Format: `schema/context-tier-3/source.schema.yaml`.")
    return out


def parent_of(rel):
    return "/".join(pathlib.PurePosixPath(rel).parts[:-1])


def render_hub(slug, rel, info, all_rels):
    title, description, extra = info
    lines = ["---", "type: hub", "---", f"# {title}", "", description, ""]
    if rel:
        lines += [f"- Folder: `{rel}/`", f"- Up: [[{hub_name(slug, parent_of(rel))}]]"]
        lines += [f"- {e}" for e in extra]
    else:
        lines += [f"- Folder: `{slug}/`"]
    kids = sorted(r for r in all_rels if r and parent_of(r) == rel)
    if kids:
        lines += ["", "## Inside", ""]
        for k in kids:
            lines.append(f"- [[{hub_name(slug, k)}]]: {blurb(all_rels[k][1])}")
    return "\n".join(lines) + "\n"


def tree(schemas, slug):
    """Return {relative folder: (hub file name, hub text)} for a company folder."""
    info = folders(schemas)
    return {rel: (hub_name(slug, rel) + ".md", render_hub(slug, rel, i, info)) for rel, i in info.items()}


def scaffold(target, schemas=None):
    """Write the tree under target. Return the folders whose hub it wrote."""
    target = pathlib.Path(target)
    made = []
    for rel, (name, text) in sorted(tree(schemas or load_schemas(), target.name).items()):
        folder = target / rel if rel else target
        folder.mkdir(parents=True, exist_ok=True)
        hub = folder / name
        if not hub.exists():
            hub.write_text(text)
            made.append(rel or ".")
    return made


def main(argv):
    parser = argparse.ArgumentParser(prog="scaffold")
    parser.add_argument("dir")
    args = parser.parse_args(argv)
    made = scaffold(args.dir)
    print(f"{len(made)} hub notes written in {args.dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
