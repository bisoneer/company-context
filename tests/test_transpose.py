import json

import pytest
import yaml

from tests.vault_factory import record, write_record
from tools import transpose
from tools.schema_lib import ROOT, load_schemas

S = load_schemas()
TARGET = "profile-page"
FIELD = "About"


def profile_doc(**over):
    doc = {"tool": "Acme Reach", "category": "other", "research": "sources.md", "verified": "2026-12-02",
           "status": "verified",
           "targets": [{"id": TARGET, "kind": "form", "write_mode": "paste", "fields": [
               {"tool_field": FIELD, "where": "Settings", "type": "text", "required": True,
                "maps_to": ["company.description"], "limit": {"max_chars": 500}},
               {"tool_field": "Tagline", "where": "Settings", "type": "text", "required": False,
                "maps_to": ["company.tagline"]},
               {"tool_field": "Billing email", "where": "Settings", "type": "text", "required": False,
                "unmapped_reason": "Operational setting."}]}]}
    doc.update(over)
    return doc


def make_profile(tmp_path, **over):
    run = tmp_path / "run"
    run.mkdir(exist_ok=True)
    (run / "sources.md").write_text("Read the vendor's import template.\n")
    path = run / "profile.yaml"
    path.write_text(yaml.safe_dump(profile_doc(**over), sort_keys=False))
    return path


def make_vault(tmp_path, **over):
    vault = tmp_path / "vault"
    data = {**record("company", S), "status": "approved", "visibility": "shareable",
            "description": "We make widgets.", **over}
    write_record(vault, data, S)
    return vault


def build(tmp_path, **over):
    vault = make_vault(tmp_path, **over)
    profile = make_profile(tmp_path)
    out, _, _ = transpose.scaffold(vault, profile)
    return vault, profile, out


def load(out):
    return json.loads((out / f"{TARGET}.json").read_text())


def save(out, doc):
    (out / f"{TARGET}.json").write_text(json.dumps(doc))


def field(doc, name=FIELD):
    return next(f for f in doc["fields"] if f["tool_field"] == name)


def test_scaffold_writes_to_the_vaults_transpose_folder_by_default(tmp_path):
    _, profile, out = build(tmp_path)
    assert out == tmp_path / "vault" / "transpose" / "acme-reach"
    assert {p.name for p in out.iterdir()} == {f"{TARGET}.json", f"{TARGET}.md", "vault-transpose-acme-reach.md"}
    f = field(load(out))
    assert f["final"] == "We make widgets."
    assert f["candidates"][0]["path"] == "company.description"
    md = (out / f"{TARGET}.md").read_text()
    assert "## About (required)" in md and "We make widgets." in md
    assert "Manual: the profile maps nothing here" in md
    assert f"| {TARGET} | paste |" in (out / "vault-transpose-acme-reach.md").read_text()


def test_scaffold_refuses_to_write_inside_the_vault(tmp_path):
    vault = make_vault(tmp_path)
    profile = make_profile(tmp_path)
    with pytest.raises(ValueError, match="inside the vault"):
        transpose.scaffold(vault, profile, vault / "context-tier-1" / "company")
    assert not (vault / "context-tier-1" / "company" / f"{TARGET}.json").exists()


def test_scaffold_refuses_existing_targets_without_refresh(tmp_path):
    vault, profile, out = build(tmp_path)
    with pytest.raises(ValueError, match="--refresh"):
        transpose.scaffold(vault, profile)


def test_refresh_keeps_a_reworded_final_when_the_vault_is_unchanged(tmp_path):
    vault, profile, out = build(tmp_path)
    doc = load(out)
    field(doc)["final"] = "Widgets, made well."
    save(out, doc)
    _, _, reset = transpose.scaffold(vault, profile, refresh=True)
    assert field(load(out))["final"] == "Widgets, made well."
    assert reset == []


def test_refresh_resets_a_reworded_final_when_the_vault_changed(tmp_path):
    vault, profile, out = build(tmp_path)
    doc = load(out)
    field(doc)["final"] = "Widgets, made well."
    save(out, doc)
    make_vault(tmp_path, description="We make gadgets.")
    _, _, reset = transpose.scaffold(vault, profile, refresh=True)
    assert field(load(out))["final"] == "We make gadgets."
    assert reset == [f"{TARGET}/{FIELD}"]


def test_profile_must_point_at_real_schema_paths(tmp_path):
    bad = profile_doc()
    bad["targets"][0]["fields"][0]["maps_to"] = ["company.not_a_field"]
    profile = make_profile(tmp_path, targets=bad["targets"])
    with pytest.raises(ValueError, match="unknown schema path company.not_a_field"):
        transpose.read_profile(profile)


def test_profile_needs_its_research_file(tmp_path):
    profile = make_profile(tmp_path)
    (profile.parent / "sources.md").unlink()
    with pytest.raises(ValueError, match="research file sources.md not found"):
        transpose.read_profile(profile)


def test_profile_needs_a_reason_for_unmapped_fields(tmp_path):
    bad = profile_doc()
    del bad["targets"][0]["fields"][2]["unmapped_reason"]
    profile = make_profile(tmp_path, targets=bad["targets"])
    with pytest.raises(ValueError, match="no unmapped_reason"):
        transpose.read_profile(profile)


def test_missing_or_non_profile_file_is_a_clean_error(tmp_path):
    with pytest.raises(ValueError, match="no profile at"):
        transpose.read_profile(tmp_path / "nope.yaml")
    junk = tmp_path / "junk.yaml"
    junk.write_text("- just\n- a list\n")
    with pytest.raises(ValueError, match="is not a profile"):
        transpose.read_profile(junk)


def test_paths_lists_schema_paths_and_filters():
    everything = transpose.list_paths()
    assert "company.description" in everything and len(everything) > 50
    assert transpose.list_paths("TAGLINE") == [p for p in everything if "tagline" in p.lower()] != []


def test_check_passes_on_a_fresh_scaffold(tmp_path):
    _, _, out = build(tmp_path)
    assert [e for d in transpose.read_docs(out) for e in transpose.doc_errors(d)] == []


def test_check_flags_a_final_value_the_vault_does_not_hold(tmp_path):
    _, _, out = build(tmp_path)
    doc = load(out)
    other = field(doc, "Billing email")
    other["final"] = "An invented claim."
    assert any("Billing email" in e and "holds nothing" in e for e in transpose.doc_errors(doc))


def test_check_flags_an_empty_required_field_and_a_broken_limit(tmp_path):
    _, _, out = build(tmp_path)
    doc = load(out)
    f = field(doc)
    f["final"] = None
    assert any("required and empty" in e for e in transpose.doc_errors(doc))
    f["final"] = "x" * 1000
    assert any("limit is 500" in e for e in transpose.doc_errors(doc))


def test_render_rewrites_markdown_from_the_edited_json(tmp_path):
    _, _, out = build(tmp_path)
    doc = load(out)
    field(doc)["final"] = "Widgets, made well."
    save(out, doc)
    assert transpose.main(["render", str(out)]) == 0
    assert "Widgets, made well." in (out / f"{TARGET}.md").read_text()


def test_fence_outgrows_backticks_in_the_value():
    assert transpose.fence("plain") == "```"
    assert transpose.fence("a ```` b") == "`````"


def test_cli_exit_codes(tmp_path, capsys):
    vault = make_vault(tmp_path)
    profile = make_profile(tmp_path)
    out = vault / "transpose" / "acme-reach"
    assert transpose.main(["validate-profile", str(profile)]) == 0
    assert transpose.main(["paths", "--match", "company.desc"]) == 0
    assert transpose.main(["scaffold", str(vault), str(profile)]) == 0
    assert transpose.main(["check", str(out)]) == 0
    assert transpose.main(["scaffold", str(vault), str(profile)]) == 2
    assert transpose.main(["scaffold", str(vault), str(tmp_path / "missing.yaml")]) == 2
    assert transpose.main(["scaffold", str(vault), str(profile), "--refresh", "--target", "nope"]) == 2
    assert transpose.main(["check", str(tmp_path / "empty")]) == 2
    doc = load(out)
    field(doc)["final"] = None
    save(out, doc)
    assert transpose.main(["check", str(out)]) == 1
    assert "required and empty" in capsys.readouterr().out
