"""Build fictional, schema-valid, core-complete records straight from the schemas.

Every record is named sample-<entity> and every reference points at those, so any subset of
entities is internally consistent as long as the referenced entities are also written.
"""
import pathlib

import yaml

from tools.schema_lib import load_schemas, resolve

BASE_KEYS = {"type", "id", "name", "status"}


def sample_id(entity):
    return "sample-" + entity.replace("_", "-")


def gen(node, root):
    node = resolve(node, root)
    if "const" in node:
        return node["const"]
    if "enum" in node:
        return node["enum"][0]
    if node.get("x-ref"):
        return sample_id(node["x-ref"])
    kind = node.get("type")
    if kind == "string":
        pattern = node.get("pattern", "")
        if "\\d{4}" in pattern:
            return "2026-01-01"
        if "https?" in pattern:
            return "https://example.com/sample"
        return "sample-id" if pattern else "Sample text"
    if kind == "integer":
        return 1
    if kind == "boolean":
        return True
    if kind == "array":
        if node.get("x-binding"):
            return [{"type": "persona", "id": sample_id("persona")}]
        return [gen(node["items"], root)]
    if kind == "object":
        return {key: gen(sub, root) for key, sub in node.get("properties", {}).items()}
    raise ValueError(f"cannot generate for {node}")


def record(entity, schemas=None, fields="core"):
    """One record for `entity`. fields='core' fills core and required fields, 'all' fills everything."""
    schemas = schemas or load_schemas()
    schema = schemas[entity]
    wanted = {k for k, p in schema["properties"].items()
              if fields == "all" or p.get("x-tier") == "core" or k in schema["required"]}
    data = {"type": entity, "id": sample_id(entity), "name": sample_id(entity).replace("-", " ").title(),
            "status": "draft"}
    for key in schema["properties"]:
        if key in wanted and key not in BASE_KEYS:
            data[key] = sample_id("role") if key == "owner" else gen(schema["properties"][key], schema)
    return data


def write_record(root, data, schemas=None):
    schemas = schemas or load_schemas()
    folder = pathlib.Path(root) / schemas[data["type"]]["x-dir"]
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{data['id']}.md"
    path.write_text("---\n" + yaml.safe_dump(data, sort_keys=False) + "---\n")
    return path


def build_vault(root, entities=None, fields="core"):
    schemas = load_schemas()
    for entity in entities or list(schemas):
        write_record(root, record(entity, schemas, fields), schemas)
    return pathlib.Path(root)
