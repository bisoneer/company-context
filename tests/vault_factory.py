"""Build fictional, schema-valid, core-complete records straight from the schemas.

Every record is named sample-<entity> and every reference points at those, so any subset of
entities is internally consistent as long as the referenced entities are also written.
"""
import pathlib

import yaml

from tools.sample import gen, sample_id
from tools.schema_lib import load_schemas, record_dir

BASE_KEYS = {"type", "id", "name", "status"}
PRIVATE_NONE = []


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
            data[key] = PRIVATE_NONE if key == "private_fields" else sample_id("role") if key == "owner" else gen(schema["properties"][key], schema)
    return data


def write_record(root, data, schemas=None):
    schemas = schemas or load_schemas()
    folder = pathlib.Path(root) / record_dir(schemas[data["type"]])
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{data['id']}.md"
    path.write_text("---\n" + yaml.safe_dump(data, sort_keys=False) + "---\n")
    return path


def build_vault(root, entities=None, fields="core"):
    schemas = load_schemas()
    for entity in entities or list(schemas):
        write_record(root, record(entity, schemas, fields), schemas)
    return pathlib.Path(root)
