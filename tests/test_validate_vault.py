import textwrap

from tools.schema_lib import load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()

PERSONA = """
    ---
    type: persona
    id: security-leader
    name: Security Leader
    status: draft
    ---
    Body.
    """
OFFERING = """
    ---
    type: offering
    id: widget-pro
    name: Widget Pro
    status: draft
    summary: One sentence.
    availability: ga
    personas: [security-leader]
    ---
    """


def put(root, rel, text):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip())


def good(tmp_path):
    put(tmp_path, "context-tier-1/personas/security-leader.md", PERSONA)
    put(tmp_path, "context-tier-1/offerings/widget-pro.md", OFFERING)
    return tmp_path


def test_good_vault_has_no_errors(tmp_path):
    assert validate_vault(good(tmp_path), S) == []


def test_missing_required_field(tmp_path):
    v = good(tmp_path)
    put(v, "context-tier-1/personas/security-leader.md", PERSONA.replace("    name: Security Leader\n", ""))
    assert any("'name' is a required property" in e for e in validate_vault(v, S))


def test_unknown_field_is_rejected(tmp_path):
    v = good(tmp_path)
    put(v, "context-tier-1/personas/security-leader.md", PERSONA.replace("status: draft", "status: draft\n    colour: red"))
    assert any("Additional properties" in e for e in validate_vault(v, S))


def test_id_must_match_filename(tmp_path):
    v = good(tmp_path)
    (v / "context-tier-1/personas/security-leader.md").rename(v / "context-tier-1/personas/other-name.md")
    assert any("must equal file name" in e for e in validate_vault(v, S))


def test_note_must_sit_in_its_entity_folder(tmp_path):
    v = good(tmp_path)
    (v / "context-tier-1/personas/security-leader.md").rename(v / "context-tier-1/offerings/security-leader.md")
    assert any("belong in context-tier-1/personas/" in e for e in validate_vault(v, S))


def test_broken_reference_is_reported(tmp_path):
    v = good(tmp_path)
    (v / "context-tier-1/personas/security-leader.md").unlink()
    assert any("broken reference persona:security-leader" in e for e in validate_vault(v, S))


def test_missing_frontmatter_is_reported(tmp_path):
    v = good(tmp_path)
    put(v, "context-tier-1/personas/plain.md", "no frontmatter here\n")
    assert any("missing frontmatter" in e for e in validate_vault(v, S))


def test_unknown_type_is_reported(tmp_path):
    v = good(tmp_path)
    put(v, "context-tier-1/personas/odd.md", "---\ntype: widget\nid: odd\n---\n")
    assert any("unknown type" in e for e in validate_vault(v, S))


def test_private_fields_must_name_a_field_the_record_can_hide(tmp_path):
    put(tmp_path, "context-tier-1/offerings/widget-pro.md",
        OFFERING.replace("personas:", "private_fields: [availability, nonsense, summary]\n    personas:"))
    put(tmp_path, "context-tier-1/personas/security-leader.md", PERSONA)
    errors = validate_vault(tmp_path, S)
    assert sum("private_fields" in e for e in errors) == 3


def test_a_record_may_hide_a_real_optional_field(tmp_path):
    put(tmp_path, "context-tier-1/offerings/widget-pro.md",
        OFFERING.replace("personas:", "pricing: {summary: Per seat.}\n    private_fields: [pricing]\n    personas:"))
    put(tmp_path, "context-tier-1/personas/security-leader.md", PERSONA)
    assert validate_vault(tmp_path, S) == []
