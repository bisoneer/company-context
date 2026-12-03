"""Load and check context.yaml: entity order, tiers, roles and who owns what."""
import pathlib

import yaml

from tools.schema_lib import ROOT

MANIFEST_FILE = "context.yaml"
TIERS = ("core", "recommended", "advanced")


def load_manifest(vault=None):
    """The vault's own context.yaml when it has one, else the default shipped with this repo."""
    if vault is not None and (pathlib.Path(vault) / MANIFEST_FILE).exists():
        return yaml.safe_load((pathlib.Path(vault) / MANIFEST_FILE).read_text())
    return yaml.safe_load((ROOT / MANIFEST_FILE).read_text())


def role_ids(manifest):
    return {role["id"] for role in manifest["roles"]}


def manifest_errors(manifest, schemas):
    errors = []
    listed = [e["name"] for e in manifest["entities"]]
    for name in sorted(set(listed)):
        if listed.count(name) > 1:
            errors.append(f"entity {name} is listed more than once")
    for entity in manifest["entities"]:
        name = entity["name"]
        if name not in schemas:
            errors.append(f"entity {name} has no schema")
        elif entity["tier"] not in TIERS:
            errors.append(f"entity {name} has unknown tier {entity['tier']!r}")
        elif schemas[name]["x-tier"] != entity["tier"]:
            errors.append(f"entity {name} tier is {entity['tier']} but its schema says {schemas[name]['x-tier']}")
    for name in sorted(set(schemas) - set(listed)):
        errors.append(f"entity {name} has a schema but is not listed")
    seen = set()
    for role in manifest["roles"]:
        if role["id"] in seen:
            errors.append(f"duplicate role {role['id']}")
        seen.add(role["id"])
        for name in role["owns"]:
            if name not in schemas:
                errors.append(f"role {role['id']} owns unknown entity {name}")
    return errors
