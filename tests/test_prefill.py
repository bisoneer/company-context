"""Reuse: answers already in the vault that can fill other fields, and real questions via x-ask."""
import json
import re
import subprocess
import sys

import pytest

from tests.vault_factory import record, write_record
from tools.gen_questions import entity_file
from tools.prefill import main, prefill, reuse_specs
from tools.profile import all_paths
from tools.schema_lib import ROOT, load_schemas

S = load_schemas()


def rec(entity, rid, **over):
    return record(entity, S) | {"id": rid, "name": rid.title()} | over


def vault(tmp_path, *records):
    for data in records:
        write_record(tmp_path, data, S)
    return tmp_path


def by_field(items):
    return {i["field"]: i["candidates"] for i in items}


def test_every_reuse_entry_points_at_a_real_path():
    paths = all_paths(S)
    specs = reuse_specs(S)
    assert specs, "no x-reuse annotations"
    for (entity, field), entries in specs.items():
        assert field in S[entity]["properties"], (entity, field)
        for entry in entries:
            assert entry.removeprefix("<-") in paths, (entity, field, entry)


def test_a_reverse_entry_names_the_field_that_points_back_here():
    for (entity, field), entries in reuse_specs(S).items():
        for entry in entries:
            if entry.startswith("<-"):
                other, other_field = entry[2:].removesuffix("[]").split(".", 1)
                ref = S[other]["properties"][other_field]
                text = json.dumps(ref)
                assert f'"x-ref": "{entity}"' in text or f"{entity}_ref" in text, (entity, field, entry)


def test_a_forward_value_is_offered_with_where_it_came_from(tmp_path):
    root = vault(tmp_path, rec("company", "acme", regions=["EMEA", "North America"]),
                 rec("tracking_prompt_set", "tps", status="draft"))
    items = prefill(root, "tracking_prompt_set", "new-set", S)
    regions = by_field(items)["regions"]
    assert [c["value"] for c in regions] == ["EMEA", "North America"]
    assert regions[0]["from"] == "company:acme" and regions[0]["path"] == "company.regions[]"
    assert regions[0]["status"] == "draft"


def test_a_reverse_reference_offers_the_record_that_points_here(tmp_path):
    root = vault(tmp_path, rec("offering", "suite"), rec("competitor", "rival", offerings=["suite"]),
                 rec("competitor", "other", offerings=["elsewhere"]))
    found = by_field(prefill(root, "offering", "suite", S))["competitors"]
    assert [c["value"] for c in found] == ["rival"]
    assert found[0]["from"] == "competitor:rival" and found[0]["path"] == "competitor.offerings[]"


def test_both_directions_of_a_reference_are_covered(tmp_path):
    root = vault(tmp_path, rec("offering", "suite", personas=[]), rec("persona", "buyer", offerings=["suite"]))
    assert [c["value"] for c in by_field(prefill(root, "offering", "suite", S))["personas"]] == ["buyer"]
    root2 = vault(tmp_path / "b", rec("persona", "buyer", offerings=[]), rec("offering", "suite", personas=["buyer"]))
    assert [c["value"] for c in by_field(prefill(root2, "persona", "buyer", S))["offerings"]] == ["suite"]


def test_a_value_that_is_already_in_the_field_is_not_offered_again(tmp_path):
    root = vault(tmp_path, rec("company", "acme", regions=["EMEA", "APAC"]),
                 rec("tracking_prompt_set", "tps", regions=["EMEA"]))
    assert [c["value"] for c in by_field(prefill(root, "tracking_prompt_set", "tps", S))["regions"]] == ["APAC"]


def test_deprecated_records_are_never_a_source(tmp_path):
    root = vault(tmp_path, rec("company", "acme", regions=["EMEA"], status="deprecated"))
    assert "regions" not in by_field(prefill(root, "tracking_prompt_set", "new", S))


def test_a_value_found_in_two_records_is_offered_once_and_names_both(tmp_path):
    root = vault(tmp_path, rec("company", "a", regions=["EMEA"]), rec("company", "b", regions=["EMEA"]))
    regions = by_field(prefill(root, "tracking_prompt_set", "new", S))["regions"]
    assert [c["value"] for c in regions] == ["EMEA"]
    assert regions[0]["from"] == "company:a" and regions[0]["also_from"] == ["company:b"]


def test_an_answer_in_another_field_of_the_same_record_is_offered(tmp_path):
    root = vault(tmp_path, rec("company", "acme", description="", boilerplate={"short": "Short.", "long": "Long form."}))
    desc = by_field(prefill(root, "company", "acme", S))["description"]
    assert desc[0]["value"] == "Long form."
    assert desc[0]["from"] == "company:acme" and desc[0]["path"] == "company.boilerplate.long"


def test_a_filled_scalar_is_not_offered(tmp_path):
    root = vault(tmp_path, rec("company", "acme", description="Already answered.",
                               boilerplate={"short": "Short.", "long": "Long form."}))
    assert "description" not in by_field(prefill(root, "company", "acme", S))


def test_a_filled_list_is_topped_up_not_skipped(tmp_path):
    root = vault(tmp_path, rec("offering", "suite", competitors=["rival"]),
                 rec("competitor", "rival", offerings=["suite"]), rec("competitor", "second", offerings=["suite"]))
    assert [c["value"] for c in by_field(prefill(root, "offering", "suite", S))["competitors"]] == ["second"]


def test_a_record_that_does_not_exist_yet_is_treated_as_empty(tmp_path):
    root = vault(tmp_path, rec("company", "acme", regions=["EMEA"]))
    assert "regions" in by_field(prefill(root, "tracking_prompt_set", "brand-new", S))


def test_unknown_entity_is_an_error(tmp_path):
    with pytest.raises(ValueError, match="unknown entity nope"):
        prefill(tmp_path, "nope", "x", S)


def test_nothing_to_offer_gives_an_empty_list(tmp_path):
    assert prefill(vault(tmp_path), "offering", "suite", S) == []


def test_generated_questions_tell_the_agent_where_to_look_first():
    text = entity_file("offering", S["offering"])
    block = text.split("### `competitors`")[1].split("###")[0]
    assert "**Check first:**" in block and "competitor.offerings" in block


def test_fields_without_reuse_have_no_check_first_line():
    text = entity_file("company", S["company"])
    block = text.split("### `help_docs_url`")[1].split("###")[0]
    assert "**Check first:**" not in block


def test_x_ask_replaces_the_generic_question():
    prop = S["company"]["properties"]["boilerplate"]
    text = entity_file("company", S["company"])
    block = text.split("### `boilerplate`")[1].split("###")[0]
    assert prop["x-ask"] in block
    assert "Collect one entry at a time" not in block


def test_the_boilerplate_question_is_a_real_one():
    ask = S["company"]["properties"]["boilerplate"]["x-ask"]
    assert ask.rstrip().endswith("?") or "?" in ask
    for needle in ("About", "short", "long", "verbatim"):
        assert needle.lower() in ask.lower()
    assert "messaging" in ask.lower()


def test_no_generated_question_is_left_garbled():
    for entity in S:
        if entity == "common":
            continue
        text = entity_file(entity, S[entity]) if "x-tier" in S[entity] else ""
        assert "with: ." not in text, entity


def test_x_ask_is_only_text_and_never_empty():
    for entity, schema in S.items():
        for key, prop in schema.get("properties", {}).items():
            if "x-ask" in prop:
                assert isinstance(prop["x-ask"], str) and prop["x-ask"].strip(), (entity, key)


def test_the_playbook_covers_reuse_and_mining_answers():
    text = (ROOT / "onboarding" / "interview" / "README.md").read_text().lower()
    assert "tools.prefill" in text
    assert "already" in text and "do not ask again" in text
    assert re.search(r"read back", text)


def test_cli_prints_json(tmp_path, capsys):
    root = vault(tmp_path, rec("company", "acme", regions=["EMEA"]))
    assert main([str(root), "tracking_prompt_set", "new"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["entity"] == "tracking_prompt_set" and out["id"] == "new"
    assert out["fields"][0]["candidates"][0]["value"] == "EMEA"


def test_cli_text_and_errors(tmp_path, capsys):
    root = vault(tmp_path, rec("company", "acme", regions=["EMEA"]))
    assert main([str(root), "tracking_prompt_set", "new", "--format", "text"]) == 0
    out = capsys.readouterr().out
    assert "regions" in out and "company:acme" in out and "EMEA" in out
    assert main([str(root), "nope", "x"]) == 2
    assert "unknown entity nope" in capsys.readouterr().err


def test_cli_runs_as_a_module(tmp_path):
    root = vault(tmp_path, rec("company", "acme", regions=["EMEA"]))
    run = subprocess.run([sys.executable, "-m", "tools.prefill", str(root), "tracking_prompt_set", "new"],
                         cwd=ROOT, capture_output=True, text=True)
    assert run.returncode == 0, run.stderr
    assert json.loads(run.stdout)["fields"]
