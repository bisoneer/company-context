"""Tier 2 (recommended) entities: a minimal valid record for each, plus the rules that matter."""
import pytest
import yaml

from tools.schema_lib import load_schemas, record_dir
from tools.validate_vault import validate_vault

S = load_schemas()

TIER2 = ["competitor", "positioning", "buying_trigger", "voice", "stat", "offer", "rule",
         "validation", "intent_topic", "glossary", "journey"]

SOURCE = {"type": "source", "id": "deck", "name": "Deck", "status": "draft",
          "kind": "pdf", "location": "drive/deck.pdf"}
CITE = {"source": "deck", "dated": "2026-11-01", "locator": "slide 4"}

MINIMAL = {
    "competitor": {"summary": "Rival platform aimed at the same buyers."},
    "positioning": {"value_proposition": "Faster answers with less tooling."},
    "buying_trigger": {"statement": "A new executive takes over the function."},
    "voice": {"summary": "Plain, direct and specific. No hype."},
    "stat": {"statement": "Customers cut cycle time by half", "value": "50", "unit": "percent",
             "as_of": "2026-09-30", "citation": CITE},
    "validation": {"kind": "analyst", "source_name": "Example Analyst Group", "citation": CITE},
    "intent_topic": {"topic": "incident response automation"},
    "glossary": {"definition": "A term we use in one specific way."},
    "offer": {"summary": "A free 30 minute audit of the buyer's current setup."},
    "rule": {"statement": "Never contact government email domains."},
    "journey": {"stages": [{"name": "Awareness"}]},
}


def write(root, entity, body, rid="one"):
    schema = S[entity]
    folder = root / record_dir(schema)
    folder.mkdir(parents=True, exist_ok=True)
    record = {"type": entity, "id": rid, "name": rid.title(), "status": "draft", **body}
    (folder / f"{rid}.md").write_text("---\n" + yaml.safe_dump(record, sort_keys=False) + "---\n")


def vault(tmp_path, entity, body):
    src = tmp_path / record_dir(S["source"])
    src.mkdir(parents=True, exist_ok=True)
    (src / "deck.md").write_text("---\n" + yaml.safe_dump(SOURCE, sort_keys=False) + "---\n")
    write(tmp_path, entity, body)
    return validate_vault(tmp_path, S)


@pytest.mark.parametrize("entity", TIER2)
def test_entity_exists_and_is_recommended_tier(entity):
    assert S[entity]["x-tier"] == "recommended"


@pytest.mark.parametrize("entity", TIER2)
def test_minimal_record_is_valid(tmp_path, entity):
    assert vault(tmp_path, entity, MINIMAL[entity]) == []


@pytest.mark.parametrize("entity", TIER2)
def test_unknown_field_is_rejected(tmp_path, entity):
    errors = vault(tmp_path, entity, MINIMAL[entity] | {"made_up_field": "x"})
    assert any("made_up_field" in e for e in errors)


@pytest.mark.parametrize("entity", ["stat", "validation"])
def test_citation_is_required(tmp_path, entity):
    body = {k: v for k, v in MINIMAL[entity].items() if k != "citation"}
    assert any("citation" in e for e in vault(tmp_path, entity, body))


@pytest.mark.parametrize("entity", ["stat", "validation"])
def test_empty_citation_is_rejected(tmp_path, entity):
    assert vault(tmp_path, entity, MINIMAL[entity] | {"citation": {"locator": "p. 3"}}) != []


@pytest.mark.parametrize("entity", ["stat", "validation"])
def test_citation_can_point_at_a_url(tmp_path, entity):
    cite = {"url": "https://example.com/report", "dated": "2026-10-01"}
    assert vault(tmp_path, entity, MINIMAL[entity] | {"citation": cite}) == []


def test_stat_needs_an_as_of_date(tmp_path):
    body = {k: v for k, v in MINIMAL["stat"].items() if k != "as_of"}
    assert any("as_of" in e for e in vault(tmp_path, "stat", body))


def test_citation_to_unregistered_source_is_a_broken_reference(tmp_path):
    body = MINIMAL["stat"] | {"citation": {"source": "ghost"}}
    assert any("broken reference source:ghost" in e for e in vault(tmp_path, "stat", body))


def test_buying_trigger_category_is_an_enum(tmp_path):
    ok = vault(tmp_path, "buying_trigger", MINIMAL["buying_trigger"] | {"category": "funding"})
    bad = vault(tmp_path, "buying_trigger", MINIMAL["buying_trigger"] | {"category": "vibes"})
    assert ok == [] and bad != []


def test_buying_trigger_signals_must_resolve_to_intent_topics(tmp_path):
    body = MINIMAL["buying_trigger"] | {"signals": ["missing-topic"]}
    assert any("broken reference intent_topic:missing-topic" in e
               for e in vault(tmp_path, "buying_trigger", body))


def test_validation_kind_is_an_enum(tmp_path):
    assert vault(tmp_path, "validation", MINIMAL["validation"] | {"kind": "rumor"}) != []


def test_competitor_offering_link_must_resolve(tmp_path):
    body = MINIMAL["competitor"] | {"offerings": ["missing-offering"]}
    assert any("broken reference offering:missing-offering" in e
               for e in vault(tmp_path, "competitor", body))


def test_offer_links_must_resolve(tmp_path):
    body = MINIMAL["offer"] | {"offerings": ["missing-offering"], "personas": ["missing-persona"]}
    errors = vault(tmp_path, "offer", body)
    assert any("broken reference offering:missing-offering" in e for e in errors)
    assert any("broken reference persona:missing-persona" in e for e in errors)


def test_offer_kind_and_expiry_are_checked(tmp_path):
    assert any("kind" in e for e in vault(tmp_path, "offer", MINIMAL["offer"] | {"kind": "freebie"}))
    assert any("expires" in e for e in vault(tmp_path / "b", "offer", MINIMAL["offer"] | {"expires": "soon"}))


def test_rule_kind_severity_and_channel_are_checked(tmp_path):
    assert any("kind" in e for e in vault(tmp_path, "rule", MINIMAL["rule"] | {"kind": "maybe"}))
    assert any("severity" in e for e in vault(tmp_path / "b", "rule", MINIMAL["rule"] | {"severity": "loud"}))
    assert any("channels" in e for e in vault(tmp_path / "c", "rule", MINIMAL["rule"] | {"channels": ["fax"]}))


def test_rule_links_must_resolve(tmp_path):
    body = MINIMAL["rule"] | {"icp": ["missing-icp"], "offerings": ["missing-offering"]}
    errors = vault(tmp_path, "rule", body)
    assert any("broken reference icp:missing-icp" in e for e in errors)
    assert any("broken reference offering:missing-offering" in e for e in errors)
