"""Every entity and field must carry the metadata the interview and the tool-mapping skill rely on."""
import textwrap

from tools.schema_lib import load_schemas, parse_note, resolve

S = load_schemas()
ENTITY_TIERS = {"core", "recommended", "advanced"}
FIELD_TIERS = {"core", "extended"}
FIELD_KINDS = {"prose", "enum", "number", "date", "boolean", "list", "reference", "citation", "structured", "text"}
CORE_ENTITIES = {"company", "offering", "icp", "persona"}
BASE_FIELDS = {"type", "id", "name", "status", "visibility", "origin", "owner",
               "answered_by", "answered_on", "sources", "notes"}


def test_every_entity_has_an_entity_tier():
    for name, schema in S.items():
        assert schema.get("x-tier") in ENTITY_TIERS, name


def test_core_entities_are_exactly_the_tier_one_set():
    assert {n for n, s in S.items() if s["x-tier"] == "core"} == CORE_ENTITIES


def test_every_top_level_field_is_described_tiered_and_aliased():
    for name, schema in S.items():
        for key, prop in schema["properties"].items():
            where = f"{name}.{key}"
            assert prop.get("description"), where
            assert isinstance(prop.get("aliases"), list), where
            assert prop.get("kind") in FIELD_KINDS, where
            assert prop.get("x-tier") in FIELD_TIERS, where


def test_every_entity_has_the_common_record_fields():
    for name, schema in S.items():
        assert BASE_FIELDS <= set(schema["properties"]), name


def test_lifecycle_visibility_and_origin_enums():
    schema = S["persona"]
    props = {k: resolve(schema["properties"][k], schema) for k in ("status", "visibility", "origin")}
    assert props["status"]["enum"] == ["draft", "in-review", "approved", "live", "deprecated"]
    assert props["visibility"]["enum"] == ["internal", "shareable", "public"]
    assert props["origin"]["enum"] == ["human", "agent", "import"]


def test_core_entities_have_core_fields_so_tier_one_stays_short():
    for name in CORE_ENTITIES:
        core = [k for k, p in S[name]["properties"].items()
                if p["x-tier"] == "core" and k not in BASE_FIELDS]
        assert 2 <= len(core) <= 8, (name, core)


def test_unquoted_yaml_dates_stay_strings(tmp_path):
    note = tmp_path / "n.md"
    note.write_text(textwrap.dedent("""\
        ---
        answered_on: 2026-12-02
        ---
        body
        """))
    data, _ = parse_note(note)
    assert data == {"answered_on": "2026-12-02"}
