"""Every entity must be able to produce a valid record, which proves the schemas are internally consistent."""
import pytest

from tests.vault_factory import build_vault, record
from tools.schema_lib import load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()


def test_a_full_core_vault_validates(tmp_path):
    assert validate_vault(build_vault(tmp_path), S) == []


def test_a_vault_with_every_field_filled_validates(tmp_path):
    assert validate_vault(build_vault(tmp_path, fields="all"), S) == []


@pytest.mark.parametrize("entity", sorted(S))
def test_core_record_has_every_core_field(entity):
    data = record(entity, S)
    for key, prop in S[entity]["properties"].items():
        if prop["x-tier"] == "core":
            assert key in data, (entity, key)
