import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schema"
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n?", re.S)


def load_schemas(schema_dir=SCHEMA_DIR):
    """Return {entity title: schema} with common $defs injected into each."""
    schema_dir = pathlib.Path(schema_dir)
    defs = yaml.safe_load((schema_dir / "common.schema.yaml").read_text())["$defs"]
    schemas = {}
    for p in sorted(schema_dir.glob("*.schema.yaml")):
        if p.name == "common.schema.yaml":
            continue
        s = yaml.safe_load(p.read_text())
        s["$defs"] = dict(defs)
        schemas[s["title"]] = s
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
    m = FRONTMATTER.match(text)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)), text[m.end():]
