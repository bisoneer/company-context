import copy

import yaml

from tests.vault_factory import build_vault, record, write_record
from tools.manifest import load_manifest, manifest_errors, role_ids
from tools.schema_lib import load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()
TIER_ORDER = ["core", "recommended", "advanced"]
SYSTEM_ENTITIES = {"source", "import_report"}


def test_shipped_manifest_has_no_errors():
    assert manifest_errors(load_manifest(), S) == []


def test_every_schema_is_listed_exactly_once_in_tier_order():
    entities = load_manifest()["entities"]
    names = [e["name"] for e in entities]
    assert sorted(names) == sorted(S)
    ranks = [TIER_ORDER.index(e["tier"]) for e in entities]
    assert ranks == sorted(ranks)


def test_every_entity_but_system_ones_has_an_owning_role():
    manifest = load_manifest()
    owned = {name for role in manifest["roles"] for name in role["owns"]}
    assert set(S) - owned == SYSTEM_ENTITIES


def test_unlisted_entity_is_reported():
    manifest = load_manifest()
    manifest["entities"] = [e for e in manifest["entities"] if e["name"] != "faq"]
    assert any("faq" in e for e in manifest_errors(manifest, S))


def test_entity_without_a_schema_is_reported():
    manifest = load_manifest()
    manifest["entities"].append({"name": "spaceship", "tier": "advanced"})
    assert any("spaceship" in e for e in manifest_errors(manifest, S))


def test_tier_mismatch_is_reported():
    manifest = load_manifest()
    manifest["entities"][0]["tier"] = "advanced"
    assert any("tier" in e for e in manifest_errors(manifest, S))


def test_role_owning_an_unknown_entity_is_reported():
    manifest = load_manifest()
    manifest["roles"][0]["owns"].append("spaceship")
    assert any("spaceship" in e for e in manifest_errors(manifest, S))


def test_duplicate_role_ids_are_reported():
    manifest = load_manifest()
    manifest["roles"].append(copy.deepcopy(manifest["roles"][0]))
    assert any("duplicate role" in e for e in manifest_errors(manifest, S))


def test_default_roles_are_available():
    assert {"product-marketing", "sales-ops", "brand-marketing", "legal-comms"} <= role_ids(load_manifest())


def test_owner_must_be_a_listed_role(tmp_path):
    data = record("persona", S) | {"owner": "wizards"}
    write_record(tmp_path, data, S)
    assert any("owner 'wizards'" in e for e in validate_vault(tmp_path, S))


def test_listed_role_is_accepted_as_owner(tmp_path):
    write_record(tmp_path, record("persona", S) | {"owner": "sales-ops"}, S)
    assert validate_vault(tmp_path, S) == []


def test_vault_manifest_can_add_its_own_roles(tmp_path):
    custom = load_manifest()
    custom["roles"].append({"id": "field-marketing", "name": "Field marketing", "owns": ["channel"]})
    (tmp_path / "context.yaml").write_text(yaml.safe_dump(custom))
    write_record(tmp_path, record("persona", S) | {"owner": "field-marketing"}, S)
    assert validate_vault(tmp_path, S) == []


def test_a_role_record_also_counts_as_an_owner(tmp_path):
    build_vault(tmp_path, ["persona", "role"])
    write_record(tmp_path, record("persona", S) | {"owner": "sample-role"}, S)
    assert validate_vault(tmp_path, S) == []


def test_offering_can_name_its_competitors(tmp_path):
    build_vault(tmp_path, ["offering", "competitor"])
    write_record(tmp_path, record("offering", S) | {"competitors": ["sample-competitor"]}, S)
    assert validate_vault(tmp_path, S) == []
    write_record(tmp_path, record("offering", S) | {"competitors": ["ghost"]}, S)
    assert any("broken reference competitor:ghost" in e for e in validate_vault(tmp_path, S))
