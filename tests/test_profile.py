import copy

import pytest
import yaml

from tools.profile import all_paths, load_profiles, main, profile_errors, uncovered
from tools.schema_lib import load_schemas

PATHS = {"persona.name", "persona.titles[]", "offering.summary", "persona.id"}


def make(**over):
    doc = {
        "tool": "T", "category": "abm", "research": "targets/research/t.md", "verified": "2026-12-02", "status": "verified",
        "targets": [{"id": "x", "kind": "form", "write_mode": "overwrite",
                     "fields": [{"tool_field": "F", "where": "Settings", "type": "text", "required": False,
                                 "maps_to": ["persona.name"]}]}],
    }
    doc.update(over)
    return doc


def field(doc, **over):
    doc["targets"][0]["fields"][0].update(over)
    return doc


def root(tmp_path):
    (tmp_path / "targets/research").mkdir(parents=True, exist_ok=True)
    (tmp_path / "targets/research/t.md").write_text("x")
    return tmp_path


def errors(doc, tmp_path):
    return profile_errors(doc, PATHS, root(tmp_path))


def test_valid_profile_passes(tmp_path):
    assert errors(make(), tmp_path) == []


def test_unknown_schema_path_fails(tmp_path):
    assert any("unknown schema path persona.nope" in e for e in errors(field(make(), maps_to=["persona.nope"]), tmp_path))


def test_empty_mapping_needs_a_reason(tmp_path):
    doc = field(make(), maps_to=[])
    assert any("unmapped_reason" in e for e in errors(doc, tmp_path))
    assert errors(field(doc, unmapped_reason="tool asks for account data, not context"), tmp_path) == []


def test_missing_research_file_fails(tmp_path):
    assert any("research file" in e for e in profile_errors(make(), PATHS, tmp_path))


@pytest.mark.parametrize("key,value", [("verified", "soon"), ("category", "magic"), ("status", "maybe"),
                                       ("tool", ""), ("research", 5)])
def test_bad_top_level_values_fail(tmp_path, key, value):
    assert errors(make(**{key: value}), tmp_path) != []


@pytest.mark.parametrize("key,value", [("kind", "magic"), ("write_mode", "telepathy"), ("id", "Bad Id")])
def test_bad_target_values_fail(tmp_path, key, value):
    doc = make()
    doc["targets"][0][key] = value
    assert errors(doc, tmp_path) != []


def test_write_mode_is_required(tmp_path):
    doc = make()
    del doc["targets"][0]["write_mode"]
    assert any("write_mode" in e for e in errors(doc, tmp_path))


@pytest.mark.parametrize("missing", ["tool_field", "where", "type", "required"])
def test_field_keys_are_required(tmp_path, missing):
    doc = make()
    del doc["targets"][0]["fields"][0][missing]
    assert any(missing in e for e in errors(doc, tmp_path))


def test_required_must_be_a_boolean(tmp_path):
    assert errors(field(make(), required="no"), tmp_path) != []


def test_enum_type_needs_choices(tmp_path):
    assert any("enum" in e for e in errors(field(make(), type="enum"), tmp_path))
    assert errors(field(make(), type="enum", enum=["a", "b"]), tmp_path) == []


def test_choices_on_a_non_enum_type_fail(tmp_path):
    assert any("enum" in e for e in errors(field(make(), enum=["a"]), tmp_path))


def test_limits_take_positive_integers_only(tmp_path):
    assert errors(field(make(), limit={"max_chars": 500, "max_items": 5, "max_bytes": 1000, "note": "x"}), tmp_path) == []
    for bad in ({"max_chars": 0}, {"max_chars": "500"}, {"max_words": 5}, {}):
        assert errors(field(make(), limit=bad), tmp_path) != [], bad


def test_duplicate_target_ids_fail(tmp_path):
    doc = make()
    doc["targets"].append(copy.deepcopy(doc["targets"][0]))
    assert any("duplicate target x" in e for e in errors(doc, tmp_path))


def test_duplicate_field_names_in_a_target_fail(tmp_path):
    doc = make()
    doc["targets"][0]["fields"].append(copy.deepcopy(doc["targets"][0]["fields"][0]))
    assert any("duplicate field F" in e for e in errors(doc, tmp_path))


def test_the_same_field_name_may_repeat_across_targets(tmp_path):
    doc = make()
    other = copy.deepcopy(doc["targets"][0])
    other["id"] = "y"
    doc["targets"].append(other)
    assert errors(doc, tmp_path) == []


def test_a_target_may_have_no_fields(tmp_path):
    doc = make()
    doc["targets"][0]["fields"] = []
    assert errors(doc, tmp_path) == []


def test_coverage_ignores_agent_profiles_and_exempt_patterns():
    agent = make(category="agent")
    agent["targets"] = [{"id": "a", "kind": "agent-file", "write_mode": "paste",
                         "fields": [{"tool_field": "all", "where": "file", "type": "prose", "required": False,
                                     "maps_to": ["offering.summary", "persona.titles[]"]}]}]
    assert uncovered([make(), agent], PATHS, ["*.id"]) == ["offering.summary", "persona.titles[]"]


def test_loader_reads_profile_files_and_skips_the_schema(tmp_path):
    (tmp_path / "a.profile.yaml").write_text("tool: A\n")
    (tmp_path / "profile.schema.yaml").write_text("title: profile\n")
    (tmp_path / "notes.yaml").write_text("tool: N\n")
    assert [p["tool"] for p in load_profiles(tmp_path)] == ["A"]


def test_loader_keeps_dates_as_strings(tmp_path):
    (tmp_path / "a.profile.yaml").write_text("verified: 2026-12-02\n")
    assert load_profiles(tmp_path)[0]["verified"] == "2026-12-02"


def test_shipped_profiles_are_valid():
    paths = all_paths(load_schemas())
    for doc in load_profiles():
        assert profile_errors(doc, paths) == [], doc["tool"]


def test_main_reports_errors_and_exits_one(tmp_path, capsys):
    (tmp_path / "bad.profile.yaml").write_text("tool: Bad\n")
    assert main(["--dir", str(tmp_path)]) == 1
    assert "bad.profile.yaml" in capsys.readouterr().out


def test_coverage_is_a_report_not_a_failure(tmp_path, capsys):
    (tmp_path / "t.profile.yaml").write_text(yaml.safe_dump(make(research="targets/research/README.md")))
    assert main(["--dir", str(tmp_path), "--coverage"]) == 0
    out = capsys.readouterr().out
    assert "not asked for by any tool" in out
    assert "persona.name" not in out


def test_main_exits_zero_on_an_empty_directory(tmp_path):
    assert main(["--dir", str(tmp_path)]) == 0
