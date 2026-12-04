#!/usr/bin/env python3
"""Validate a filled-in vault against schema/. Usage: python -m tools.validate_vault <vault-dir>"""
import pathlib
import sys

from jsonschema import Draft202012Validator

from tools.manifest import MANIFEST_FILE, load_manifest, manifest_errors, role_ids
from tools.schema_lib import iter_refs, load_schemas, parse_note, record_dir, vault_notes


def validate_vault(vault, schemas):
    vault = pathlib.Path(vault)
    manifest = load_manifest(vault)
    errors, known, notes = [], set(), []
    if (vault / MANIFEST_FILE).exists():
        errors.extend(f"{MANIFEST_FILE}: {e}" for e in manifest_errors(manifest, schemas))
    roles = role_ids(manifest)
    for path in vault_notes(vault):
        if path.name == "README.md":
            continue
        rel = path.relative_to(vault)
        data, _ = parse_note(path)
        if not isinstance(data, dict):
            errors.append(f"{rel}: missing frontmatter")
            continue
        schema = schemas.get(data.get("type"))
        if schema is None:
            errors.append(f"{rel}: unknown type {data.get('type')!r}")
            continue
        for e in sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: list(map(str, e.path))):
            where = ".".join(str(p) for p in e.path) or "(root)"
            errors.append(f"{rel}: {where}: {e.message}")
        for name in data.get("private_fields") or []:
            if name not in schema["properties"] or name in schema.get("required", []) or name == "private_fields":
                errors.append(f"{rel}: private_fields: {name!r} is not a field this record can hide")
        if data.get("id") != path.stem:
            errors.append(f"{rel}: id {data.get('id')!r} must equal file name {path.stem!r}")
        if rel.parent.as_posix() != record_dir(schema):
            errors.append(f"{rel}: {data['type']} notes belong in {record_dir(schema)}/")
        known.add((data["type"], path.stem))
        notes.append((rel, data, schema))
    for rel, data, schema in notes:
        for target, ref in iter_refs(schema, data, schema):
            if (target, ref) not in known:
                errors.append(f"{rel}: broken reference {target}:{ref}")
        errors.extend(binding_errors(rel, data, schema, schemas, known))
        owner = data.get("owner")
        if owner and owner not in roles and ("role", owner) not in known:
            errors.append(f"{rel}: owner {owner!r} is not a listed role")
    return errors


def binding_errors(rel, data, schema, schemas, known):
    """Check fields marked x-binding: each {type, id} must name a known entity and an existing record."""
    errors = []
    for key, prop in schema["properties"].items():
        if not prop.get("x-binding"):
            continue
        for binding in data.get(key) or []:
            if not isinstance(binding, dict) or "type" not in binding:
                continue
            kind, ref = binding["type"], binding.get("id")
            if kind not in schemas:
                errors.append(f"{rel}: {key}: unknown binding type {kind!r}")
            elif ref is not None and (kind, ref) not in known:
                errors.append(f"{rel}: broken binding {kind}:{ref}")
    return errors


def main(argv):
    vault = pathlib.Path(argv[1])
    errors = validate_vault(vault, load_schemas())
    if errors:
        print("\n".join(errors))
        return 1
    count = sum(1 for p in vault_notes(vault) if p.name != "README.md")
    print(f"OK: {count} notes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
