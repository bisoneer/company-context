import re

import pytest

from tools.gen_questions import main, render
from tools.manifest import load_manifest
from tools.schema_lib import load_schemas, tier_dir

S = load_schemas()
M = load_manifest()
FILES = render(S, M)


def test_one_file_per_entity_in_manifest_order():
    names = [e["name"] for e in M["entities"]]
    expected = [f"{tier_dir(S[name])}/{i:02d}-{name.replace('_', '-')}.md" for i, name in enumerate(names, 1)]
    assert list(FILES) == expected


@pytest.mark.parametrize("entity", sorted(S))
def test_every_field_has_a_question(entity):
    text = next(t for f, t in FILES.items() if re.fullmatch(rf"\d+-{entity.replace('_', '-')}\.md", f.rsplit("/", 1)[-1]))
    for key in S[entity]["properties"]:
        assert f"### `{key}`" in text, (entity, key)


@pytest.mark.parametrize("entity", sorted(S))
def test_core_fields_come_before_extended_fields(entity):
    text = next(t for f, t in FILES.items() if re.fullmatch(rf"\d+-{entity.replace('_', '-')}\.md", f.rsplit("/", 1)[-1]))
    if "## Extended fields" in text:
        core_part, extended_part = text.split("## Extended fields")
        for key, prop in S[entity]["properties"].items():
            if prop["x-tier"] == "core":
                assert f"### `{key}`" in core_part
            else:
                assert f"### `{key}`" in extended_part


def test_file_states_the_tier_and_where_records_live():
    text = FILES["context-tier-1/01-company.md"]
    assert "Tier: core" in text
    assert "`context-tier-1/company/`" in text


def test_required_fields_are_marked():
    assert "Required" in FILES["context-tier-1/01-company.md"]


def test_enum_questions_list_the_choices():
    assert "ga, beta, roadmap" in FILES["context-tier-1/02-offering.md"]


def test_reference_questions_name_the_target():
    assert "`persona`" in FILES["context-tier-1/02-offering.md"]


def test_every_question_shows_the_shape_of_an_answer():
    for text in FILES.values():
        assert text.count("### `") == text.count("```yaml")


def test_output_is_deterministic():
    assert render(S, M) == FILES


def test_check_passes_when_files_are_current(tmp_path):
    assert main(["--out", str(tmp_path)]) == 0
    assert main(["--out", str(tmp_path), "--check"]) == 0


def test_check_fails_when_a_file_is_stale(tmp_path):
    main(["--out", str(tmp_path)])
    (tmp_path / "context-tier-1/01-company.md").write_text("old")
    assert main(["--out", str(tmp_path), "--check"]) == 1


def test_check_fails_when_a_file_is_missing(tmp_path):
    main(["--out", str(tmp_path)])
    (tmp_path / "context-tier-1/03-icp.md").unlink()
    assert main(["--out", str(tmp_path), "--check"]) == 1


def test_check_fails_on_a_leftover_generated_file(tmp_path):
    main(["--out", str(tmp_path)])
    (tmp_path / "context-tier-2/99-retired.md").write_text("old")
    assert main(["--out", str(tmp_path), "--check"]) == 1


def test_generating_removes_leftover_files_but_keeps_the_readme(tmp_path):
    (tmp_path / "README.md").write_text("keep")
    (tmp_path / "99-retired.md").write_text("old")
    (tmp_path / "context-tier-2").mkdir()
    (tmp_path / "context-tier-2/99-retired.md").write_text("old")
    main(["--out", str(tmp_path)])
    assert (tmp_path / "README.md").read_text() == "keep"
    assert not (tmp_path / "99-retired.md").exists()
    assert not (tmp_path / "context-tier-2/99-retired.md").exists()


def test_committed_questions_are_current():
    assert main(["--check"]) == 0


def test_every_question_file_sits_in_its_entitys_tier_folder():
    for rel in FILES:
        tier, name = rel.split("/")
        entity = next(e for e in S if re.fullmatch(rf"\d+-{e.replace('_', '-')}\.md", name.rsplit("/", 1)[-1]))
        assert tier == tier_dir(S[entity])
