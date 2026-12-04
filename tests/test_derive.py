import json
import subprocess
import sys

import pytest
import yaml

from tests.vault_factory import record, write_record
from tools.derive import derive, extract, load_profile, main
from tools.schema_lib import ROOT, load_schemas

S = load_schemas()
OK = {"status": "approved", "visibility": "public"}


def field(name, maps, **over):
    f = {"tool_field": name, "where": "Settings", "type": "text", "required": False, "maps_to": maps}
    f.update(over)
    return f


def profile(*fields):
    return {"tool": "T", "category": "abm", "research": "targets/research/t.md", "verified": "2026-12-02", "status": "verified",
            "targets": [{"id": "x", "kind": "form", "write_mode": "paste", "fields": list(fields)}]}


def vault(tmp_path, *extra):
    for data in extra:
        write_record(tmp_path, data, S)
    return tmp_path


def persona(pid="p1", **over):
    return record("persona", S) | {"id": pid, "name": f"Name {pid}", "titles": ["VP", "Director"]} | OK | over


def result(tmp_path, prof, **kw):
    out = derive(tmp_path, prof, S, **kw)
    return out["targets"][0]["fields"], out


def test_extract_reads_scalars_lists_and_nested_lists():
    data = {"name": "A", "titles": ["x", "y"], "facts": [{"label": "l1"}, {"label": "l2"}], "empty": [], "blank": ""}
    assert extract(data, "name") == ["A"]
    assert extract(data, "titles[]") == ["x", "y"]
    assert extract(data, "facts[].label") == ["l1", "l2"]
    assert extract(data, "empty[]") == [] and extract(data, "blank") == [] and extract(data, "missing") == []


def test_scalar_values_come_back_tagged_with_their_record(tmp_path):
    fields, _ = result(vault(tmp_path, persona("p1"), persona("p2")), profile(field("Persona name", ["persona.name"])))
    assert fields[0]["status"] == "filled"
    assert fields[0]["values"] == [{"path": "persona.name", "record": "p1", "value": "Name p1"},
                                   {"path": "persona.name", "record": "p2", "value": "Name p2"}]


def test_a_field_with_several_paths_collects_all_of_them(tmp_path):
    fields, _ = result(vault(tmp_path, persona()), profile(field("Who", ["persona.name", "persona.titles[]"])))
    assert [v["path"] for v in fields[0]["values"]] == ["persona.name", "persona.titles[]", "persona.titles[]"]


def test_empty_when_no_record_has_a_value(tmp_path):
    fields, out = result(vault(tmp_path), profile(field("Persona name", ["persona.name"], required=True)))
    assert fields[0]["status"] == "empty"
    assert out["gaps"]["required"] == ["x/Persona name"]


def test_optional_gaps_are_listed_apart_from_required_ones(tmp_path):
    _, out = result(vault(tmp_path), profile(field("A", ["persona.name"], required=True), field("B", ["persona.name"])))
    assert out["gaps"] == {"required": ["x/A"], "optional": ["x/B"]}


def test_unmapped_fields_are_not_gaps(tmp_path):
    fields, out = result(vault(tmp_path), profile(field("Alerts", [], unmapped_reason="operational", required=True)))
    assert fields[0]["status"] == "unmapped"
    assert out["gaps"] == {"required": [], "optional": []}


@pytest.mark.parametrize("over", [{"status": "draft"}, {"status": "in-review"}, {"status": "deprecated"},
                                  {"visibility": "internal"}])
def test_records_that_are_not_approved_and_public_are_held_back(tmp_path, over):
    fields, out = result(vault(tmp_path, persona(**over)), profile(field("N", ["persona.name"])))
    assert fields[0]["status"] == "empty"
    assert [h["record"] for h in out["held_back"]] == ["persona:p1"]


def test_a_record_with_no_visibility_is_public(tmp_path):
    data = persona()
    del data["visibility"]
    fields, out = result(vault(tmp_path, data), profile(field("N", ["persona.name"])))
    assert fields[0]["status"] == "filled" and out["held_back"] == []


def test_private_fields_stay_out_of_tool_values_unless_internal_is_included(tmp_path):
    root = vault(tmp_path, persona(private_fields=["summary"]))
    prof = profile(field("D", ["persona.summary"]))
    assert result(root, prof)[0][0]["status"] == "empty"
    assert result(root, prof, include_internal=True)[0][0]["status"] == "filled"


def test_the_hold_back_reason_names_what_failed(tmp_path):
    _, out = result(vault(tmp_path, persona(status="draft")), profile(field("N", ["persona.name"])))
    assert out["held_back"][0]["reason"] == "status draft"


def test_live_and_public_records_pass(tmp_path):
    fields, _ = result(vault(tmp_path, persona(status="live", visibility="public")), profile(field("N", ["persona.name"])))
    assert fields[0]["status"] == "filled"


def test_include_flags_relax_the_filter(tmp_path):
    prof = profile(field("N", ["persona.name"]))
    root = vault(tmp_path, persona(status="draft", visibility="internal"))
    assert result(root, prof)[0][0]["status"] == "empty"
    assert result(root, prof, include_drafts=True)[0][0]["status"] == "empty"
    assert result(root, prof, include_internal=True)[0][0]["status"] == "empty"
    assert result(root, prof, include_drafts=True, include_internal=True)[0][0]["status"] == "filled"


def test_deprecated_records_are_never_used(tmp_path):
    fields, _ = result(vault(tmp_path, persona(status="deprecated")), profile(field("N", ["persona.name"])),
                       include_drafts=True, include_internal=True)
    assert fields[0]["status"] == "empty"


def test_only_records_of_the_mapped_entity_are_read(tmp_path):
    offering = record("offering", S) | {"id": "o1", "name": "Offer"} | OK
    fields, _ = result(vault(tmp_path, persona(), offering), profile(field("N", ["offering.name"])))
    assert [v["record"] for v in fields[0]["values"]] == ["o1"]


def test_max_chars_over_the_limit_is_a_problem(tmp_path):
    prof = profile(field("N", ["persona.name"], limit={"max_chars": 5}))
    fields, _ = result(vault(tmp_path, persona()), prof)
    assert fields[0]["problems"] == ["7 characters, limit is 5"]


def test_max_chars_counts_every_value_plus_a_newline_between_them(tmp_path):
    prof = profile(field("N", ["persona.titles[]"], limit={"max_chars": 10}))
    assert result(vault(tmp_path, persona()), prof)[0][0]["problems"] == ["11 characters, limit is 10"]
    prof = profile(field("N", ["persona.titles[]"], limit={"max_chars": 11}))
    assert result(vault(tmp_path, persona()), prof)[0][0]["problems"] == []


def test_max_items_over_the_limit_is_a_problem(tmp_path):
    prof = profile(field("N", ["persona.titles[]"], limit={"max_items": 1}))
    assert result(vault(tmp_path, persona()), prof)[0][0]["problems"] == ["2 items, limit is 1"]


def test_max_bytes_counts_utf8_bytes(tmp_path):
    prof = profile(field("N", ["persona.name"], limit={"max_bytes": 5}))
    fields, _ = result(vault(tmp_path, persona(name="ééé")), prof)
    assert fields[0]["problems"] == ["6 bytes, limit is 5"]


def test_a_value_outside_the_enum_is_a_problem(tmp_path):
    prof = profile(field("N", ["persona.seniority"], type="enum", enum=["Director", "VP"]))
    fields, _ = result(vault(tmp_path, persona(seniority="C-level")), prof)
    assert fields[0]["problems"] == ["'C-level' is not one of Director, VP"]


def test_fit_problems_roll_up_into_the_summary(tmp_path):
    prof = profile(field("N", ["persona.name"], limit={"max_chars": 5}))
    _, out = result(vault(tmp_path, persona()), prof)
    assert out["problems"] == ["x/N: 7 characters, limit is 5"]


def test_a_target_filter_picks_one_target(tmp_path):
    prof = profile(field("N", ["persona.name"]))
    prof["targets"].append({"id": "y", "kind": "list", "write_mode": "paste", "fields": [field("M", ["persona.name"])]})
    out = derive(vault(tmp_path, persona()), prof, S, target="y")
    assert [t["id"] for t in out["targets"]] == ["y"]
    with pytest.raises(ValueError, match="no target z"):
        derive(tmp_path, prof, S, target="z")


def test_the_output_carries_write_mode_and_filters(tmp_path):
    out = derive(vault(tmp_path), profile(field("N", ["persona.name"])), S)
    assert out["targets"][0]["write_mode"] == "paste"
    assert out["filters"] == {"include_drafts": False, "include_internal": False}


def profiles(tmp_path):
    """A folder with one made-up tool, acme, that has an api target and a form target."""
    doc = profile(field("Persona name", ["persona.name"]))
    doc["tool"] = "Acme"
    doc["targets"] = [
        {"id": "personas", "kind": "api", "write_mode": "paste", "fields": [field("Persona name", ["persona.name"])]},
        {"id": "icp", "kind": "form", "write_mode": "paste",
         "fields": [field("Industry", ["icp.industries[]"], required=True)]},
    ]
    folder = tmp_path / "profiles"
    folder.mkdir()
    (folder / "acme.profile.yaml").write_text(yaml.safe_dump(doc, sort_keys=False))
    return str(folder)


def test_load_profile_finds_a_tool_by_file_stem_or_name(tmp_path):
    folder = profiles(tmp_path)
    assert load_profile("acme", folder)["tool"] == "Acme"
    assert load_profile("ACME", folder)["tool"] == "Acme"
    with pytest.raises(ValueError, match="no profile for nope"):
        load_profile("nope", folder)


def test_cli_prints_json_and_exits_zero(tmp_path, capsys):
    root = vault(tmp_path / "v", persona())
    assert main([str(root), "acme", "--target", "personas", "--profiles", profiles(tmp_path)]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["tool"] == "Acme"
    assert out["targets"][0]["id"] == "personas"


def test_cli_exits_one_on_a_fit_problem_or_required_gap_with_strict(tmp_path, capsys):
    root = vault(tmp_path / "v")
    folder = profiles(tmp_path)
    assert main([str(root), "acme", "--target", "personas", "--profiles", folder]) == 0
    assert main([str(root), "acme", "--target", "personas", "--strict", "--profiles", folder]) == 0
    assert main([str(root), "acme", "--target", "icp", "--strict", "--profiles", folder]) == 1


def test_cli_reports_unknown_tool_and_target(tmp_path, capsys):
    folder = profiles(tmp_path)
    assert main([str(tmp_path), "nope", "--profiles", folder]) == 2
    assert main([str(tmp_path), "acme", "--target", "nope", "--profiles", folder]) == 2
    assert "no profile for nope" in capsys.readouterr().err


def test_cli_text_summary(tmp_path, capsys):
    root = vault(tmp_path / "v", persona())
    assert main([str(root), "acme", "--target", "personas", "--format", "text", "--profiles", profiles(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "Acme / personas (paste)" in out and "Persona name" in out


def test_cli_runs_as_a_module(tmp_path):
    root = vault(tmp_path / "v", persona())
    run = subprocess.run([sys.executable, "-m", "tools.derive", str(root), "acme", "--target", "personas",
                          "--profiles", profiles(tmp_path)], cwd=ROOT, capture_output=True, text=True)
    assert run.returncode == 0, run.stderr
    assert json.loads(run.stdout)["tool"] == "Acme"
