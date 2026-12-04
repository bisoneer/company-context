"""Load entity schemas, flatten them to field paths, and parse vault notes."""
import copy
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schema"
COMMON_FILE = "common.schema.yaml"
TIER_NUMBER = {"core": 1, "recommended": 2, "advanced": 3}
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
TIMESTAMP_TAG = "tag:yaml.org,2002:timestamp"
# Folders in a vault that hold files, not records. Validators skip them.
RESERVED_DIRS = ("sources/raw", "transpose", "export", "skills")


class NoDateLoader(yaml.SafeLoader):
    """Safe YAML loader that keeps 2026-12-02 as a string so schemas can pattern-check dates."""


NoDateLoader.yaml_implicit_resolvers = {
    first_char: [(tag, regexp) for tag, regexp in resolvers if tag != TIMESTAMP_TAG]
    for first_char, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def load_yaml(text):
    return yaml.load(text, Loader=NoDateLoader)


def record_dir(schema):
    """Where an entity's records live in a vault: context-tier-N/<x-dir>, N from x-tier.

    An entity with x-root: true lives straight under the vault, as <x-dir>."""
    if schema.get("x-root"):
        return schema["x-dir"]
    return f"{tier_dir(schema)}/{schema['x-dir']}"


def is_hub(path):
    """True for a hub note: navigation only, marked `type: hub` in its frontmatter."""
    head = pathlib.Path(path).read_text(errors="replace")[:300]
    if not head.startswith("---\n"):
        return False
    return "type: hub" in head[4:].split("\n---")[0].splitlines()


def vault_notes(vault):
    """Every .md file in a vault that could be a record, sorted. Skips RESERVED_DIRS and hub notes."""
    vault = pathlib.Path(vault)
    reserved = [pathlib.PurePosixPath(d).parts for d in RESERVED_DIRS]
    notes = []
    for path in sorted(vault.rglob("*.md")):
        parts = path.relative_to(vault).parts
        if not any(parts[:len(r)] == r for r in reserved) and not is_hub(path):
            notes.append(path)
    return notes


def inside_vault_records(vault, out):
    """True when out sits in a vault folder the validators read. Reserved folders are safe."""
    rel = pathlib.Path(out).resolve().relative_to(pathlib.Path(vault).resolve()).parts
    reserved = [pathlib.PurePosixPath(d).parts for d in RESERVED_DIRS]
    return not any(rel[:len(r)] == r for r in reserved)


def tier_dir(schema):
    """The tier folder an entity belongs to, in the repo's schema/ and in a vault: context-tier-N."""
    return f"context-tier-{TIER_NUMBER[schema['x-tier']]}"


def load_schemas(schema_dir=SCHEMA_DIR):
    """Return {entity title: schema} with common $defs and the shared record fields merged in.

    Schemas sit in schema/context-tier-N/. A file in the wrong tier folder is an error."""
    schema_dir = pathlib.Path(schema_dir)
    common = load_yaml((schema_dir / COMMON_FILE).read_text())
    base = common.get("record_base", {"required": [], "properties": {}})
    schemas = {}
    for path in sorted(schema_dir.glob("*.schema.yaml")) + sorted(schema_dir.glob("context-tier-*/*.schema.yaml")):
        if path.name == COMMON_FILE:
            continue
        schema = load_yaml(path.read_text())
        if path.parent.name != tier_dir(schema):
            raise ValueError(f"{path.relative_to(schema_dir)}: x-tier {schema['x-tier']} belongs in {tier_dir(schema)}/")
        schema["$defs"] = dict(common["$defs"])
        for key, prop in base["properties"].items():
            schema["properties"].setdefault(key, copy.deepcopy(prop))
        schema["required"] = sorted(set(schema.get("required", [])) | set(base["required"]))
        schemas[schema["title"]] = schema
    return schemas


def resolve(node, root):
    while "$ref" in node:
        node = root["$defs"][node["$ref"].split("/")[-1]]
    return node


def schema_paths(schema):
    """Dotted path for every leaf field, rooted at the entity title.
    Arrays add '[]'. Example: offering.use_cases[].name"""
    paths = set()

    def walk(node, prefix):
        node = resolve(node, schema)
        if node.get("type") == "object" and "properties" in node:
            for key, sub in node["properties"].items():
                walk(sub, f"{prefix}.{key}")
        elif node.get("type") == "array":
            walk(node["items"], prefix + "[]")
        else:
            paths.add(prefix)

    walk(schema, schema["title"])
    return paths


def iter_refs(node, data, root):
    """Yield (target entity, id) for every value under an x-ref field."""
    node = resolve(node, root)
    if node.get("x-ref") and isinstance(data, str):
        yield node["x-ref"], data
    elif node.get("type") == "object" and isinstance(data, dict):
        for key, sub in node.get("properties", {}).items():
            if key in data:
                yield from iter_refs(sub, data[key], root)
    elif node.get("type") == "array" and isinstance(data, list):
        for item in data:
            yield from iter_refs(node["items"], item, root)


def parse_note(path):
    """Return (frontmatter dict or None, body text)."""
    text = pathlib.Path(path).read_text()
    match = FRONTMATTER.match(text)
    if not match:
        return None, text
    return load_yaml(match.group(1)), text[match.end():]
