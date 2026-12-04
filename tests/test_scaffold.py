import pathlib

from tools import exports, scaffold, transpose, validate_vault
from tools.schema_lib import ROOT, load_schemas, record_dir, vault_notes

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
    readme = tmp_path / "context-tier-1" / "company" / "README.md"
    readme.write_text("mine")
    assert scaffold.scaffold(tmp_path) == []
    assert readme.read_text() == "mine"


def test_a_scaffolded_vault_validates(tmp_path, capsys):
    scaffold.scaffold(tmp_path)
    assert validate_vault.main(["validate_vault", str(tmp_path)]) == 0
    assert capsys.readouterr().out == "OK: 0 notes\n"


def test_the_committed_placeholder_matches_the_schemas(tmp_path):
    scaffold.scaffold(tmp_path)
    assert folders(PLACEHOLDER) == folders(tmp_path)
    for rel, text in scaffold.tree(S).items():
        assert (PLACEHOLDER / rel / "README.md").read_text() == text


def test_placeholder_holds_only_readmes():
    files = [p for p in PLACEHOLDER.rglob("*") if p.is_file()]
    assert files and all(p.name == "README.md" for p in files)


def test_validators_skip_raw_sources_transpose_and_export(tmp_path):
    scaffold.scaffold(tmp_path)
    for rel in ("sources/raw/page.md", "transpose/profound/notes.md", "export/public/okf/index.md",
                "export/internal/ai-instructions.md"):
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("not a record\n")
    assert not [p for p in vault_notes(tmp_path) if p.name != "README.md"]


def test_exports_default_to_the_audience_folder(tmp_path, capsys):
    from tests.test_exports import llms_vault
    llms_vault(tmp_path)
    assert exports.main(["llms", str(tmp_path)]) == 0
    assert (tmp_path / "export" / "public" / "llms.txt").exists()
    assert exports.main(["llms", str(tmp_path), "--audience", "internal"]) == 0
    assert (tmp_path / "export" / "internal" / "llms.txt").exists()
