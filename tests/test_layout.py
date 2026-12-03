"""The repo's schema/ and question bank use the same tier folders as a vault."""
import re
import shutil

import pytest

from tools.schema_lib import ROOT, SCHEMA_DIR, TIER_NUMBER, load_schemas, load_yaml, tier_dir

S = load_schemas()
TIERS = [f"context-tier-{n}" for n in sorted(TIER_NUMBER.values())]


def test_schema_root_holds_only_shared_files_and_the_tier_folders():
    names = sorted(p.name for p in SCHEMA_DIR.iterdir())
    assert names == sorted(["common.schema.yaml", "coverage-exempt.txt", *TIERS])


@pytest.mark.parametrize("entity", sorted(S))
def test_each_schema_file_sits_in_the_folder_its_tier_names(entity):
    assert (SCHEMA_DIR / tier_dir(S[entity]) / f"{entity}.schema.yaml").is_file()


def test_a_schema_in_the_wrong_tier_folder_is_refused(tmp_path):
    shutil.copytree(SCHEMA_DIR, tmp_path / "schema")
    wrong = tmp_path / "schema" / "context-tier-3" / "company.schema.yaml"
    shutil.move(tmp_path / "schema" / "context-tier-1" / "company.schema.yaml", wrong)
    with pytest.raises(ValueError, match="belongs in context-tier-1"):
        load_schemas(tmp_path / "schema")


def test_a_schema_left_at_the_root_is_refused(tmp_path):
    shutil.copytree(SCHEMA_DIR, tmp_path / "schema")
    shutil.move(tmp_path / "schema" / "context-tier-1" / "icp.schema.yaml", tmp_path / "schema" / "icp.schema.yaml")
    with pytest.raises(ValueError, match="belongs in context-tier-1"):
        load_schemas(tmp_path / "schema")


def test_the_manifest_tiers_match_the_schema_tiers():
    manifest = load_yaml((ROOT / "context.yaml").read_text())
    for entity in manifest["entities"]:
        assert entity["tier"] == S[entity["name"]]["x-tier"]


def test_the_readme_layout_names_every_top_level_entry():
    text = (ROOT / "README.md").read_text()
    block = re.search(r"## Repo layout\n.*?```\n(.*?)```", text, re.S).group(1)
    listed = {line.split()[0].rstrip("/") for line in block.splitlines()[1:] if re.match(r"  \S", line)}
    skipped = {".git", ".venv", ".local", ".pytest_cache", ".gitignore", "docs", "__pycache__", "pytest.ini", "requirements-dev.txt"}
    on_disk = {p.name for p in ROOT.iterdir()} - skipped
    assert listed == on_disk, (sorted(listed - on_disk), sorted(on_disk - listed))
