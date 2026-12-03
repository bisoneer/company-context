import pytest

from tools.check_sources import check_sources, read_all
from tools.completeness import completeness
from tools.derive import derive, load_profile
from tools.manifest import load_manifest
from tools.schema_lib import ROOT, load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()
VAULT = ROOT / "examples" / "thinking-machines"
CORE = ["company", "offering", "icp", "persona"]

# Required tool fields this vault cannot fill. The company's pages state no ICP firmographics and
# no persona job titles, so the ICP-driven fields stay empty on purpose.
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
    "schema-org": [],
    "semrush": ["MCP authentication"],
    "zoominfo": ["ICP attributes with weights"],
}

# Known derive issue: it measures a character limit on every record's values joined together.
# Profound takes one persona per entry, so each name is 50 characters or fewer on its own. Drop
# this entry when derive checks per record.
EXPECTED_PROBLEMS = {
    "profound": ["personas/Persona name: 63 characters, limit is 50"],
}

# The pages state no job titles, and none state the academic persona's seniority.
EXPECTED_MISSING_CORE = [
    "context-tier-1/personas/academic-researchers.md: seniority",
    "context-tier-1/personas/academic-researchers.md: titles",
    "context-tier-1/personas/ml-engineers.md: titles",
]

# Notion maps only voice, role, initiative and prompt records, none of them core.
NOTHING_FROM_CORE = {"notion"}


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


def test_every_profile_has_an_expected_result():
    names = {p.name.split(".")[0] for p in (ROOT / "targets" / "profiles").glob("*.profile.yaml")}
    assert names == set(EXPECTED_GAPS)


@pytest.mark.parametrize("tool", sorted(EXPECTED_GAPS))
def test_derive_for_tool(tool):
    out = derive(VAULT, load_profile(tool), S, include_drafts=True)
    assert out["problems"] == EXPECTED_PROBLEMS.get(tool, [])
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
