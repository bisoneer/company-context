import pathlib

import pytest

from tools import exports, scaffold, transpose, validate_vault
from tools.schema_lib import ROOT, is_hub, load_schemas, record_dir, vault_notes

S = load_schemas()
PLACEHOLDER = ROOT / "context" / "company-name"


def folders(root):
    return {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_dir()}


def test_scaffold_makes_a_folder_for_every_entity_and_the_fixed_tree(tmp_path):
    scaffold.scaffold(tmp_path)
    have = folders(tmp_path)
    for schema in S.values():
        assert record_dir(schema) in have
    assert {"sources", "sources/raw", "transpose", "export/public", "export/internal",
            "context-tier-1/company", "context-tier-2/voice", "context-tier-3/quotes",
            "context-tier-3/reports"} <= have


def test_sources_sit_at_the_company_level_not_in_a_tier(tmp_path):
    scaffold.scaffold(tmp_path)
    assert record_dir(S["source"]) == "sources"
    assert not (tmp_path / "context-tier-3" / "sources").exists()


def test_scaffold_keeps_existing_readmes(tmp_path):
    scaffold.scaffold(tmp_path)
    hub = tmp_path / "context-tier-1" / "company" / f"{tmp_path.name}-company.md"
    hub.write_text("mine")
    assert scaffold.scaffold(tmp_path) == []
    assert hub.read_text() == "mine"


def test_a_scaffolded_vault_validates(tmp_path, capsys):
    scaffold.scaffold(tmp_path)
    assert validate_vault.main(["validate_vault", str(tmp_path)]) == 0
    assert capsys.readouterr().out == "OK: 0 notes\n"


def test_the_committed_placeholder_matches_the_schemas(tmp_path):
    scaffold.scaffold(tmp_path)
    assert folders(PLACEHOLDER) == folders(tmp_path)
    for rel, (name, text) in scaffold.tree(S, PLACEHOLDER.name).items():
        assert (PLACEHOLDER / rel / name).read_text() == text


def test_placeholder_holds_only_named_hub_notes():
    files = [p for p in PLACEHOLDER.rglob("*") if p.is_file()]
    assert files and all(is_hub(p) for p in files)
    assert not [p for p in files if p.name == "README.md"]
    assert all(p.name.startswith("company-name-") for p in files)


def test_hub_names_are_unique_and_carry_the_company_slug(tmp_path):
    names = [name for name, _ in scaffold.tree(S, "acme").values()]
    assert len(names) == len(set(names))
    assert "acme-quotes.md" in names and "acme-export-public.md" in names


def test_every_hub_links_to_a_hub_that_exists(tmp_path):
    import re
    scaffold.scaffold(tmp_path)
    stems = {p.stem for p in tmp_path.rglob("*.md")}
    for hub in tmp_path.rglob("*.md"):
        for link in re.findall(r"\[\[([^\]]+)\]\]", hub.read_text()):
            assert link in stems, (hub.name, link)


def test_hubs_are_not_records(tmp_path):
    scaffold.scaffold(tmp_path)
    (tmp_path / "context-tier-1" / "company" / "acme.md").write_text("---\ntype: company\n---\n")
    assert [p.name for p in vault_notes(tmp_path)] == ["acme.md"]


def test_validators_skip_raw_sources_transpose_and_export(tmp_path):
    scaffold.scaffold(tmp_path)
    for rel in ("sources/raw/page.md", "transpose/profound/notes.md", "export/public/okf/index.md",
                "export/internal/ai-instructions.md"):
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("not a record\n")
    assert not vault_notes(tmp_path)


def test_llms_and_ai_instructions_are_always_public(tmp_path):
    from tests.test_exports import llms_vault
    llms_vault(tmp_path)
    assert exports.main(["llms", str(tmp_path)]) == 0
    assert exports.main(["ai-instructions", str(tmp_path)]) == 0
    assert (tmp_path / "export" / "public" / "llms.txt").exists()
    assert (tmp_path / "export" / "public" / "ai-instructions.md").exists()
    with pytest.raises(SystemExit):
        exports.main(["llms", str(tmp_path), "--audience", "internal"])
    with pytest.raises(SystemExit):
        exports.main(["ai-instructions", str(tmp_path), "--audience", "internal"])


def test_okf_goes_to_the_audience_folder(tmp_path):
    from tests.test_exports import llms_vault
    llms_vault(tmp_path)
    assert exports.main(["okf", str(tmp_path)]) == 0
    assert exports.main(["okf", str(tmp_path), "--audience", "internal"]) == 0
    assert (tmp_path / "export" / "public" / "okf").is_dir()
    assert (tmp_path / "export" / "internal" / "okf").is_dir()
    with pytest.raises(SystemExit):
        exports.main(["okf", str(tmp_path), "--audience", "shareable"])


def test_skills_are_grouped_by_department(tmp_path):
    scaffold.scaffold(tmp_path)
    slug = tmp_path.name
    assert (tmp_path / "skills" / f"{slug}-skills.md").exists()
    for dept in ("sales", "marketing", "customer-success"):
        assert (tmp_path / "skills" / dept / f"{slug}-skills-{dept}.md").exists()
    assert sorted(p.name for p in (tmp_path / "skills").iterdir() if p.is_dir()) == [
        "customer-success", "marketing", "sales"]


def test_skill_files_are_not_records(tmp_path):
    scaffold.scaffold(tmp_path)
    skill = tmp_path / "skills" / "marketing" / "write-in-our-voice"
    skill.mkdir()
    (skill / "SKILL.md").write_text("---\nname: write-in-our-voice\ndescription: Use when writing.\n---\nSteps.\n")
    assert not vault_notes(tmp_path)
    assert validate_vault.main(["validate_vault", str(tmp_path)]) == 0
