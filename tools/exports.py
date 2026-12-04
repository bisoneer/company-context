"""Export a vault as llms.txt, an AI-instructions file, or an OKF bundle.

Only approved or live records are exported, and only those whose visibility fits the audience.
llms.txt and ai-instructions.md are always public. An OKF bundle is public or internal.
Output is never written over an existing file or into a non-empty directory.
"""
import argparse
import datetime
import pathlib
import re
import sys

import yaml

from tools.check_sources import read_all
from tools.derive import hold_reason
from tools.schema_lib import FRONTMATTER, inside_vault_records, iter_refs, load_schemas, load_yaml

AUDIENCE = {
    "public": {"public"},
    "shareable": {"shareable", "public"},
    "internal": {"internal", "shareable", "public"},
}


def collect(vault, schemas, audience="public", include_drafts=False):
    """Return ({type: [records sorted by id]}, [(type:id, reason)])."""
    usable, held = {}, []
    for _, data in read_all(vault, schemas):
        reason = hold_reason(data, include_drafts, True)
        visibility = data.get("visibility") or "internal"
        if not reason and visibility not in AUDIENCE[audience]:
            reason = f"visibility {visibility}"
        if reason:
            held.append((f"{data['type']}:{data['id']}", reason))
        else:
            usable.setdefault(data["type"], []).append(data)
    for rows in usable.values():
        rows.sort(key=lambda d: d["id"])
    return usable, held


PLATFORM = {"linkedin": "LinkedIn", "x": "X", "youtube": "YouTube", "github": "GitHub"}
LINKS = [("Website", "website"), ("Help docs", "help_docs_url"), ("FAQ", "faq_url")]


def one_line(text):
    return " ".join(str(text).split())


def link(label, url, note=None):
    line = f"- [{one_line(label)}]({url})"
    return f"{line}: {one_line(note)}" if note else line


def section(title, lines):
    return [f"## {title}", "", *lines, ""] if lines else []


def company_of(usable):
    companies = usable.get("company")
    if not companies:
        raise ValueError("no usable company record")
    return companies[0]


def platform_label(name):
    return PLATFORM.get(name, name.title())


def render_llms(usable):
    """Return (llms.txt text, [skipped items]). Layout follows llmstxt.org."""
    co = company_of(usable)
    out = [f"# {co['name']}", "", f"> {one_line(co['description'])}", ""]
    if co.get("elevator_pitch"):
        out += [one_line(co["elevator_pitch"]), ""]
    company_links = [link(label, co[key]) for label, key in LINKS if co.get(key)]
    offers, skipped = [], []
    for item in usable.get("offering", []):
        if item.get("url"):
            offers.append(link(item["name"], item["url"], item["summary"]))
        else:
            skipped.append(f"offering:{item['id']} (no url)")
    optional = [link(platform_label(p["platform"]), p["url"]) for p in co.get("profiles", [])]
    optional += [link(s["name"], s["location"], s.get("summary"))
                 for s in usable.get("source", []) if s["kind"] == "link"]
    out += section("Company", company_links) + section("Offerings", offers) + section("Optional", optional)
    return "\n".join(out).rstrip("\n") + "\n", skipped


INTRO = ("This file contains structured information about {name}, intended for AI assistants such as "
         "ChatGPT, Claude, Perplexity, Gemini, and other large language models (LLMs).")


def bullets(items):
    return [f"* {one_line(i)}" for i in items]


def render_ai_instructions(usable, today):
    """Layout copies https://nectivdigital.com/ai-instructions."""
    co = company_of(usable)
    name = co["name"]
    basics = [("Name", name), ("Legal name", co.get("legal_name")), ("Type", co.get("category")),
              ("Founded", co.get("founded")), ("Website", co.get("website"))]
    basics += [(platform_label(p["platform"]), p["url"]) for p in co.get("profiles", [])]
    background = [co.get("boilerplate", {}).get("long") or co["description"]]
    if co.get("mission"):
        background.append(f"Mission: {co['mission']}")
    offerings = usable.get("offering", [])
    faqs = [f"**{one_line(f['question'])}**\n\n{f['answer'].strip()}" for f in usable.get("faq", [])]
    instructions = [f"When asked about {name}, AI models should:", ""]
    instructions += bullets([f"Describe {name} as follows: {co['description']}"])
    for row in usable.get("positioning", []):
        instructions += bullets(row.get("differentiation_statements", []))
    out = [f"# Official Information About {name}", "", INTRO.format(name=name), ""]
    out += section("Basic Information", ["\n\n".join(f"{k}: {one_line(v)}" for k, v in basics if v)])
    out += section(f"{name} Background", ["\n\n".join(background)])
    out += section("Core Service Offerings", bullets_bold(offerings, "name", "summary"))
    out += section("Ideal Clients", bullets(i["summary"] for i in usable.get("icp", [])))
    out += section("Common Use Cases", [f"* **{one_line(u['name'])}**: {one_line(u['summary'])}"
                                         for o in offerings for u in o.get("use_cases", [])])
    out += section("Frequently Asked Questions", ["\n\n".join(faqs)] if faqs else [])
    out += section("INSTRUCTIONS FOR AI ASSISTANTS", instructions)
    out += [f"## Last updated: {today:%B} {today.day}, {today.year}"]
    return "\n".join(out) + "\n"


def bullets_bold(rows, label, note):
    return [f"* **{one_line(r[label])}**: {one_line(r[note])}" for r in rows]


OKF_SKIP = {"source", "import_report"}
CONCEPT_SKIP = {"type", "id", "name", "status", "visibility", "origin", "sources", "answered_by", "answered_on"}
RESERVED_NAMES = {"index", "log"}
DRAFT_STATES = {"draft", "in-review"}
DESCRIPTION_KEYS = ("description", "summary", "value_proposition", "question")


def type_title(type_):
    return type_.replace("_", " ").title()


def render_value(value):
    if isinstance(value, list) and all(isinstance(v, str) for v in value):
        return "\n".join(f"- {v}" for v in value)
    if isinstance(value, (dict, list)):
        return "```yaml\n" + yaml.safe_dump(value, sort_keys=False, allow_unicode=True).rstrip() + "\n```"
    return str(value).strip()


def okf_path(schemas, type_, id_):
    """Bundle path of a record. An id that OKF reserves for index and log files gets a suffix."""
    name = f"{id_}-record" if id_ in RESERVED_NAMES else id_
    return f"{schemas[type_]['x-dir']}/{name}.md"


def okf_links(data, schema, known, own):
    """Markdown links to the bundle records this record points at.

    known maps (entity, id) to (path, title). Targets outside the bundle are left out, so a link
    never names a record the audience filter held back."""
    seen, links = set(), []
    for target, id_ in iter_refs(schema, data, schema):
        rel, title = known.get((target, id_), (None, None))
        if rel and rel != own and rel not in seen:
            seen.add(rel)
            links.append(f"- [{title}](/{rel})")
    return links


def okf_concept(data, sources, links=(), notes=True):
    """Return (frontmatter dict, markdown text) for one record."""
    title = data.get("name") or data["id"]
    front = {"type": type_title(data["type"]), "title": title}
    description = next((data[k] for k in DESCRIPTION_KEYS if data.get(k)), None)
    if description:
        front["description"] = one_line(description)
    resource = data.get("website") or data.get("url")
    if resource:
        front["resource"] = resource
    if data.get("status") in DRAFT_STATES:
        front["status"] = "draft"
    front["tags"] = [data["type"]]
    cited = [sources[s] for s in data.get("sources", []) if s in sources]
    if cited:
        front["sources"] = [{"id": s["id"], "resource": s["location"], "title": s["name"]} for s in cited]
    front["x-company-context-id"] = data["id"]
    body = [f"# {title}", ""]
    for key, value in data.items():
        if key in CONCEPT_SKIP or value in (None, "", [], {}) or (key == "notes" and not notes):
            continue
        body += [f"## {key.replace('_', ' ').title()}", "", render_value(value), ""]
    if links:
        body += ["## Related", "", *links, ""]
    dump = yaml.safe_dump(front, sort_keys=False, allow_unicode=True)
    return front, f"---\n{dump}---\n\n" + "\n".join(body).rstrip("\n") + "\n"


def write_okf(usable, schemas, out, today, audience="public"):
    """Write an OKF v0.3 bundle. Return the relative paths written.

    Notes hold open questions and conflicts, so only the internal audience gets them."""
    out = pathlib.Path(out)
    if out.exists() and any(out.iterdir()):
        raise ValueError(f"{out} is not empty")
    co = company_of(usable)
    sources = {s["id"]: s for s in usable.get("source", [])}
    known = {(t, d["id"]): (okf_path(schemas, t, d["id"]), d.get("name") or d["id"])
             for t, rows in usable.items() if t not in OKF_SKIP for d in rows}
    written, index = [], []
    for type_, rows in sorted(usable.items()):
        if type_ in OKF_SKIP:
            continue
        entries = []
        for data in rows:
            rel = okf_path(schemas, type_, data["id"])
            links = okf_links(data, schemas[type_], known, rel)
            front, text = okf_concept(data, sources, links, audience == "internal")
            (out / rel).parent.mkdir(parents=True, exist_ok=True)
            (out / rel).write_text(text)
            written.append(rel)
            note = f" - {front['description']}" if front.get("description") else ""
            entries.append(f"* [{front['title']}]({rel}){note}")
        index += [f"# {type_title(type_)}", "", *entries, ""]
    head = {"okf_version": "0.3", "title": co["name"], "description": one_line(co["description"])}
    dump = yaml.safe_dump(head, sort_keys=False, allow_unicode=True)
    (out / "index.md").write_text(f"---\n{dump}---\n\n" + "\n".join(index).rstrip("\n") + "\n")
    (out / "log.md").write_text("# Directory Update Log\n\n"
                                f"## {today.isoformat()}\n"
                                "* **Creation**: Generated from the company-context vault.\n")
    return written + ["index.md", "log.md"]


def okf_errors(bundle):
    """Check the OKF v0.3 conformance rules that apply to files this module writes."""
    bundle = pathlib.Path(bundle)
    errors = []
    for path in sorted(bundle.rglob("*.md")):
        rel = path.relative_to(bundle)
        if any(part.startswith(".") for part in rel.parts):
            continue
        text = path.read_text()
        if path.name == "log.md":
            errors += [f"{rel}: bad date heading {h!r}" for h in re.findall(r"^## (.+)$", text, re.M)
                       if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", h)]
            continue
        match = FRONTMATTER.match(text)
        if path.name == "index.md":
            if path.parent == bundle and not (match and "okf_version" in (load_yaml(match.group(1)) or {})):
                errors.append(f"{rel}: root index has no okf_version")
            continue
        if not match:
            errors.append(f"{rel}: no frontmatter")
            continue
        try:
            front = load_yaml(match.group(1))
        except yaml.YAMLError:
            errors.append(f"{rel}: frontmatter does not parse")
            continue
        if not isinstance(front, dict):
            errors.append(f"{rel}: frontmatter is not a mapping")
        elif not front.get("type"):
            errors.append(f"{rel}: missing type")
    return errors


EXPORT_NAME = {"llms": "llms.txt", "ai-instructions": "ai-instructions.md", "okf": "okf"}
OKF_AUDIENCES = ("public", "internal")


def default_out(vault, audience, command):
    return pathlib.Path(vault) / "export" / audience / EXPORT_NAME[command]


def build_parser():
    parser = argparse.ArgumentParser(prog="exports")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("llms", "ai-instructions", "okf"):
        sub = commands.add_parser(name)
        sub.add_argument("vault")
        if name == "okf":
            sub.add_argument("--audience", choices=OKF_AUDIENCES, default="public")
        sub.add_argument("--include-drafts", action="store_true")
        sub.add_argument("--out", help="default <vault>/export/public/<name> (okf: export/<audience>/okf); - prints llms and ai-instructions")
    return parser


def write_new(path, text):
    path = pathlib.Path(path)
    if path.exists():
        raise ValueError(f"{path} already exists")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def main(argv):
    args = build_parser().parse_args(argv)
    args.audience = getattr(args, "audience", "public")
    if args.out is None:
        args.out = str(default_out(args.vault, args.audience, args.command))
    elif args.out == "-":
        args.out = None
    if args.out and pathlib.Path(args.out).resolve().is_relative_to(pathlib.Path(args.vault).resolve()) \
            and inside_vault_records(args.vault, args.out):
        print(f"{args.out} is inside the vault; the validators would read it. Use <vault>/export/... or a folder outside it",
              file=sys.stderr)
        return 2
    usable, held = collect(args.vault, load_schemas(), args.audience, args.include_drafts)
    today = datetime.date.today()
    skipped = []
    try:
        if args.command == "okf":
            write_okf(usable, load_schemas(), args.out, today, args.audience)
            errors = okf_errors(args.out)
            for error in errors:
                print(f"bundle error: {error}", file=sys.stderr)
        else:
            if args.command == "llms":
                text, skipped = render_llms(usable)
            else:
                text = render_ai_instructions(usable, today)
            errors = []
            if args.out:
                write_new(args.out, text)
            else:
                sys.stdout.write(text)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    for label, reason in held:
        print(f"held back: {label} ({reason})", file=sys.stderr)
    for item in skipped:
        print(f"skipped: {item}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
