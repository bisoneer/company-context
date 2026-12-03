from tools.check_sources import check_sources, read_all
from tools.completeness import completeness
from tools.manifest import load_manifest
from tools.schema_lib import ROOT, load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()
VAULT = ROOT / "examples" / "thinking-machines"
CORE = ["company", "offering", "icp", "persona"]

# The pages state no job titles, and none state the academic persona's seniority.
EXPECTED_MISSING_CORE = [
    "context-tier-1/personas/academic-researchers.md: seniority",
    "context-tier-1/personas/academic-researchers.md: titles",
    "context-tier-1/personas/ml-engineers.md: titles",
]


def test_vault_validates():
    assert validate_vault(VAULT, S) == []


def test_core_tier_is_complete_except_for_the_stated_gaps():
    r = completeness(VAULT, S, load_manifest(VAULT))
    assert r["tiers"]["core"]["percent"] == 100
    assert r["missing_core_fields"] == EXPECTED_MISSING_CORE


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


def test_no_headquarters_is_invented():
    for _, data in read_all(VAULT, S):
        if data["type"] == "company":
            assert not [loc for loc in data.get("locations", []) if loc.get("kind") == "headquarters"]
