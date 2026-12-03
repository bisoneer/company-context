import pytest

from tools.check_sources import check_sources, read_all
from tools.completeness import completeness
from tools.derive import derive, load_profile
from tools.manifest import load_manifest
from tools.schema_lib import ROOT, load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()
VAULT = ROOT / "examples" / "hockeystack"
CORE = ["company", "offering", "icp", "persona"]

# Required tool fields a core-only vault cannot fill, per tool. Prompts, agents, auth and AI
# switches belong to the advanced tier. The two ICP entries stay open because the company
# publishes no industry, employee, revenue or geography ranges, and the example does not invent them.
EXPECTED_GAPS = {
    "6sense": ["AI Settings master switch", "Generated summary"],
    "ahrefs": ["Prompt generator count", "Prompt generator language", "Prompt locations"],
    "clay": ["Proposal payload", "Review revision"],
    "dreamdata": [],
    "hockeystack": [
        "AI property instructions", "AI property name", "AI property output type",
        "Account segment (ICP criteria)", "Motion outreach strategy prompt",
        "Motion personas, views, product, task types, rank",
    ],
    "notion": ["Custom Agent instructions"],
    "profound": ["Agent instructions", "Monitor query", "Prompt text", "Prompt topic"],
    "semrush": ["MCP authentication"],
    "zoominfo": ["ICP attributes with weights"],
}


# Notion maps only voice, role, initiative and prompt records, none of them core.
NOTHING_FROM_CORE = {"notion"}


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


def test_every_profile_has_an_expected_result():
    names = {p.name.split(".")[0] for p in (ROOT / "profiles").glob("*.profile.yaml")}
    assert names == set(EXPECTED_GAPS)


@pytest.mark.parametrize("tool", sorted(EXPECTED_GAPS))
def test_derive_for_tool(tool):
    out = derive(VAULT, load_profile(tool), S, include_drafts=True)
    assert out["problems"] == []
    assert out["held_back"] == []
    gaps = sorted(f["tool_field"] for t in out["targets"] for f in t["fields"]
                  if f["required"] and f["status"] != "filled")
    assert gaps == EXPECTED_GAPS[tool]
    filled = [f for t in out["targets"] for f in t["fields"] if f["status"] == "filled"]
    assert bool(filled) == (tool not in NOTHING_FROM_CORE)


def test_drafts_are_held_without_the_flag():
    out = derive(VAULT, load_profile("zoominfo"), S)
    assert out["held_back"]
    assert all(h["reason"].startswith("status") for h in out["held_back"])
