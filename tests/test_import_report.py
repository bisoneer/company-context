import pytest

from tests.vault_factory import build_vault, record, write_record
from tools.schema_lib import load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()
BASE = ["source", "persona"]


def test_import_report_is_an_advanced_entity():
    assert S["import_report"]["x-tier"] == "advanced"
    assert S["import_report"]["x-dir"] == "import-reports"


def test_import_report_validates_with_every_field_filled(tmp_path):
    build_vault(tmp_path, BASE)
    data = record("import_report", S, fields="all")
    del data["owner"]
    write_record(tmp_path, data, S)
    assert validate_vault(tmp_path, S) == []


def test_report_needs_a_source_and_mapped_records():
    assert {"source", "mapped"} <= set(S["import_report"]["required"])


def test_mapped_record_that_does_not_exist_is_broken(tmp_path):
    build_vault(tmp_path, BASE)
    write_record(tmp_path, record("import_report", S) | {"mapped": [{"type": "persona", "id": "ghost"}]}, S)
    assert any("broken binding persona:ghost" in e for e in validate_vault(tmp_path, S))


def test_conflict_on_a_missing_record_is_broken(tmp_path):
    build_vault(tmp_path, BASE)
    conflict = {"type": "persona", "id": "ghost", "summary": "x", "resolution": "pending"}
    write_record(tmp_path, record("import_report", S) | {"conflicts": [conflict]}, S)
    assert any("broken binding persona:ghost" in e for e in validate_vault(tmp_path, S))


def test_conflict_resolution_is_an_enum(tmp_path):
    build_vault(tmp_path, BASE)
    conflict = {"type": "persona", "id": "sample-persona", "summary": "x", "resolution": "shrug"}
    write_record(tmp_path, record("import_report", S) | {"conflicts": [conflict]}, S)
    assert validate_vault(tmp_path, S) != []


def test_unmapped_items_need_a_reason(tmp_path):
    build_vault(tmp_path, BASE)
    write_record(tmp_path, record("import_report", S) | {"unmapped": [{"item": "A slogan."}]}, S)
    assert validate_vault(tmp_path, S) != []
