#!/usr/bin/env python3
"""Create the empty folder tree for one company's context.

Usage: python -m tools.scaffold <dir>
Makes <dir>/sources/raw, one folder per entity under context-tier-1/2/3, transpose/ and
export/public + export/internal. Every folder gets a README.md that says what goes in it. The
README comes from the schema, so the tree always matches the schema. Existing files are kept.
"""
import argparse
import pathlib
import sys

from tools.schema_lib import ROOT, TIER_NUMBER, load_schemas, record_dir, tier_dir

PLACEHOLDER = ROOT / "context" / "company-name"

FIXED = {
    "sources": ("Raw intake material.\n\n"
                "`raw/` holds each file exactly as received (PDF, HTML, export, deck). Next to it, "
                "one `src-<id>.md` note per file or link records where it came from. Records cite "
                "these notes in their `sources:` field. See `schema/context-tier-3/source.schema.yaml`.\n"),
    "sources/raw": ("Drop the original files here, unchanged. Nothing in this folder is read as a "
                    "record. Write a `src-<id>.md` note in `../` for each file.\n"),
    "transpose": ("One folder per tool the context is fitted to, named for the tool (for example "
                  "`profound/`). Each holds the files `python -m tools.transpose scaffold` writes. "
                  "Nothing in this folder is read as a record.\n"),
    "export": ("Finished exports. `public/` holds only what is cleared for the public. `internal/` "
               "holds everything. Never publish from `internal/`. Nothing in this folder is read "
               "as a record.\n"),
    "export/public": ("`python -m tools.exports okf|llms|ai-instructions <vault> --audience public` "
                      "writes here: `okf/`, `llms.txt`, `ai-instructions.md`.\n"),
    "export/internal": ("`python -m tools.exports okf|llms|ai-instructions <vault> --audience internal` "
                        "writes here, in the same layout as `public/`. Keep it private.\n"),
}

TIER_BLURB = {
    1: "Core. The company, who it sells to, and what it sells.",
    2: "Recommended. How the company positions, sounds and competes.",
    3: "Advanced. Evidence, assets, reports and working records.",
}


def entity_readme(name, schema):
    return (f"# {schema['x-dir']}\n\n{schema['description']}\n\n"
            f"Entity: `{name}`. One note per record, named `<id>.md`, in the format "
            f"`schema/{tier_dir(schema)}/{name}.schema.yaml` defines.\n")


def tree(schemas):
    """Return {relative folder: README text} for a company folder."""
    out = dict(FIXED)
    for n in sorted(TIER_NUMBER.values()):
        out[f"context-tier-{n}"] = f"# context-tier-{n}\n\n{TIER_BLURB[n]}\n"
    for name, schema in sorted(schemas.items()):
        if schema.get("x-root"):
            out[schema["x-dir"]] = FIXED["sources"]
        else:
            out[record_dir(schema)] = entity_readme(name, schema)
    return out


def scaffold(target, schemas=None):
    """Write the tree under target. Return the folders it made or filled in."""
    target = pathlib.Path(target)
    made = []
    for rel, text in sorted(tree(schemas or load_schemas()).items()):
        folder = target / rel
        folder.mkdir(parents=True, exist_ok=True)
        readme = folder / "README.md"
        if not readme.exists():
            readme.write_text(text)
            made.append(rel)
    return made


def main(argv):
    parser = argparse.ArgumentParser(prog="scaffold")
    parser.add_argument("dir")
    args = parser.parse_args(argv)
    made = scaffold(args.dir)
    print(f"{len(made)} folders ready in {args.dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
