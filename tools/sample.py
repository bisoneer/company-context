"""Generate fictional placeholder values from a schema node.

Used to show the shape of an answer in the question bank and to build test vaults.
Every reference points at sample-<entity>, so records built this way link to each other.
"""
from tools.schema_lib import resolve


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
        if "@" in pattern:
            return "sample@example.com"
        return "sample-id" if pattern else "Sample text"
    if kind == "integer":
        return 1
    if kind == "boolean":
        return True
    if kind == "array":
        item = gen(node["items"], root)
        if node.get("x-binding"):
            item |= {"type": "persona", "id": sample_id("persona")}
        return [item]
    if kind == "object":
        return {key: gen(sub, root) for key, sub in node.get("properties", {}).items()}
    raise ValueError(f"cannot generate for {node}")
