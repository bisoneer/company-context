from tools.check_sources import check_sources, read_all
from tools.completeness import completeness
from tools.manifest import load_manifest
from tools.schema_lib import ROOT, load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()
VAULT = ROOT / "examples" / "hockeystack"
CORE = ["company", "offering", "icp", "persona"]



def test_vault_validates():
    assert validate_vault(VAULT, S) == []


def test_core_tier_is_complete():
    r = completeness(VAULT, S, load_manifest(VAULT))
    assert r["tiers"]["core"]["percent"] == 100
    assert r["missing_core_fields"] == []


def test_every_record_is_a_draft_with_sources():
    for rel, data in read_all(VAULT, S):
        assert data["status"] == "draft", rel
        if data["type"] in CORE:
            assert data.get("sources"), rel


def test_sources_resolve():
    errors, warnings = check_sources(VAULT, S)
    assert errors == [] and warnings == []


def test_example_has_one_company_and_the_core_entities():
    types = [d["type"] for _, d in read_all(VAULT, S)]
    for entity in CORE:
        assert entity in types
    assert types.count("company") == 1
