"""Tier 3 (advanced) entities: minimal valid records and the approval, either-or and binding rules."""
import pytest
import yaml

from tools.schema_lib import load_schemas, record_dir
from tools.validate_vault import validate_vault

S = load_schemas()

TIER3 = ["prompt", "visual_identity", "customer_quote", "logo_permission", "buying_group",
         "initiative", "messaging_asset", "tracking_prompt_set", "goal", "role", "channel", "faq"]

SOURCE = {"type": "source", "id": "deck", "name": "Deck", "status": "draft",
          "kind": "pdf", "location": "drive/deck.pdf"}
PERSONA = {"type": "persona", "id": "buyer", "name": "Buyer", "status": "draft"}
CITE = {"source": "deck", "dated": "2026-11-01", "locator": "p. 2"}

MINIMAL = {
    "prompt": {"purpose": "Draft a landing page.", "body": "Write a page for {{offering}}."},
    "visual_identity": {"design_brief": "Clean, high-contrast layouts. Deep blue and white."},
    "customer_quote": {"quote": "It saved us a week every month.", "speaker_title": "Director of Operations",
                       "citation": CITE},
    "logo_permission": {"customer": "Example Customer", "approval_ref": CITE},
    "buying_group": {"personas": ["buyer"]},
    "initiative": {"objective": "Launch the new offering to existing accounts."},
    "messaging_asset": {"kind": "email", "body": "Subject: A faster way to close the books"},
    "tracking_prompt_set": {"prompts": ["best tools for month-end close"]},
    "goal": {"statement": "Grow pipeline from mid-market accounts."},
    "role": {"responsibilities": ["Owns the ICP definition"]},
    "channel": {"kind": "email", "summary": "Monthly customer newsletter."},
    "faq": {"question": "How long does setup take?", "answer": "Most teams are live in a week."},
}


def write(root, folder, record):
    path = root / folder
    path.mkdir(parents=True, exist_ok=True)
    (path / f"{record['id']}.md").write_text("---\n" + yaml.safe_dump(record, sort_keys=False) + "---\n")


def vault(tmp_path, entity, body, extra=()):
    write(tmp_path, record_dir(S["source"]), SOURCE)
    write(tmp_path, record_dir(S["persona"]), PERSONA)
    for record in extra:
        write(tmp_path, record_dir(S[record["type"]]), record)
    write(tmp_path, record_dir(S[entity]),
          {"type": entity, "id": "one", "name": "One", "status": "draft", **body})
    return validate_vault(tmp_path, S)


@pytest.mark.parametrize("entity", TIER3)
def test_entity_exists_and_is_advanced_tier(entity):
    assert S[entity]["x-tier"] == "advanced"


@pytest.mark.parametrize("entity", TIER3)
def test_minimal_record_is_valid(tmp_path, entity):
    assert vault(tmp_path, entity, MINIMAL[entity]) == []


@pytest.mark.parametrize("entity", TIER3)
def test_unknown_field_is_rejected(tmp_path, entity):
    assert any("made_up_field" in e for e in vault(tmp_path, entity, MINIMAL[entity] | {"made_up_field": 1}))


def test_visual_identity_accepts_a_pasted_prompt_alone(tmp_path):
    assert vault(tmp_path, "visual_identity", {"design_brief": "Paste of a design prompt."}) == []


def test_visual_identity_accepts_structured_fields_alone(tmp_path):
    body = {"color_tokens": [{"name": "primary", "value": "#0B3D91", "role": "brand"}]}
    assert vault(tmp_path, "visual_identity", body) == []


def test_visual_identity_accepts_both(tmp_path):
    body = {"design_brief": "Brief.", "type_styles": [{"name": "heading", "font": "Example Sans"}]}
    assert vault(tmp_path, "visual_identity", body) == []


def test_visual_identity_with_neither_is_rejected(tmp_path):
    assert vault(tmp_path, "visual_identity", {"overview": "Just an overview."}) != []


@pytest.mark.parametrize("entity,field", [("customer_quote", "citation"), ("logo_permission", "approval_ref")])
def test_approval_evidence_is_required(tmp_path, entity, field):
    body = {k: v for k, v in MINIMAL[entity].items() if k != field}
    assert any(field in e for e in vault(tmp_path, entity, body))


@pytest.mark.parametrize("entity,field", [("customer_quote", "citation"), ("logo_permission", "approval_ref")])
def test_approval_evidence_must_name_something(tmp_path, entity, field):
    assert vault(tmp_path, entity, MINIMAL[entity] | {field: {"locator": "p. 2"}}) != []


def test_logo_permitted_uses_is_an_enum(tmp_path):
    assert vault(tmp_path, "logo_permission", MINIMAL["logo_permission"] | {"permitted_uses": ["web"]}) == []
    assert vault(tmp_path, "logo_permission", MINIMAL["logo_permission"] | {"permitted_uses": ["billboards"]}) != []


def test_prompt_body_is_required(tmp_path):
    body = {k: v for k, v in MINIMAL["prompt"].items() if k != "body"}
    assert any("body" in e for e in vault(tmp_path, "prompt", body))


def test_prompt_binding_to_existing_record_is_valid(tmp_path):
    body = MINIMAL["prompt"] | {"context_bindings": [{"type": "persona", "id": "buyer", "fields": ["pain_points"]}]}
    assert vault(tmp_path, "prompt", body) == []


def test_prompt_binding_to_missing_record_is_broken(tmp_path):
    body = MINIMAL["prompt"] | {"context_bindings": [{"type": "persona", "id": "ghost"}]}
    assert any("broken binding persona:ghost" in e for e in vault(tmp_path, "prompt", body))


def test_prompt_binding_to_unknown_type_is_rejected(tmp_path):
    body = MINIMAL["prompt"] | {"context_bindings": [{"type": "spaceship", "id": "x"}]}
    assert vault(tmp_path, "prompt", body) != []


def test_prompt_binding_by_selector_needs_no_id(tmp_path):
    body = MINIMAL["prompt"] | {"context_bindings": [{"type": "persona", "selector": "status=approved"}]}
    assert vault(tmp_path, "prompt", body) == []


def test_prompt_binding_needs_an_id_or_a_selector(tmp_path):
    body = MINIMAL["prompt"] | {"context_bindings": [{"type": "persona"}]}
    assert vault(tmp_path, "prompt", body) != []


def test_buying_group_needs_at_least_one_persona(tmp_path):
    assert vault(tmp_path, "buying_group", {"personas": []}) != []


def test_tracking_prompt_set_needs_at_least_one_prompt(tmp_path):
    assert vault(tmp_path, "tracking_prompt_set", {"prompts": []}) != []
