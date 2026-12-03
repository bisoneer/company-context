import pathlib
import re

import pytest

from tools.schema_lib import load_yaml, parse_note

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = ["company-context-setup", "company-context-intake", "company-context-transpose", "company-context-exports"]
REQUIRED = {
    "company-context-setup": ["validate_vault"],
    "company-context-intake": ["validate_vault", "check_sources", "completeness", "prefill"],
    "company-context-transpose": ["transpose"],
    "company-context-exports": ["exports"],
}


def skill(name):
    return parse_note(ROOT / "skills" / name / "SKILL.md")


def schema(path):
    return load_yaml((ROOT / "schema" / path).read_text())


@pytest.mark.parametrize("name", NAMES)
def test_frontmatter(name):
    front, _ = skill(name)
    assert set(front) == {"name", "description"}
    assert front["name"] == name
    assert 20 < len(front["description"]) <= 1024


@pytest.mark.parametrize("name", NAMES)
def test_every_tool_command_exists(name):
    _, body = skill(name)
    for module in re.findall(r"python -m tools\.(\w+)", body):
        assert (ROOT / "tools" / f"{module}.py").exists(), module


@pytest.mark.parametrize("name", NAMES)
def test_every_repo_path_exists(name):
    _, body = skill(name)
    pattern = r"`((?:onboarding|targets|schema|tools|tests|examples|skills|hooks)/[\w./-]+)`"
    for rel in re.findall(pattern, body):
        assert (ROOT / rel).exists(), rel


@pytest.mark.parametrize("name", NAMES)
def test_required_commands_present(name):
    _, body = skill(name)
    for module in REQUIRED[name]:
        assert f"python -m tools.{module}" in body, module


def test_intake_names_every_enum_value():
    _, body = skill("company-context-intake")
    common = schema("common.schema.yaml")["$defs"]
    kinds = schema("context-tier-3/source.schema.yaml")["properties"]["kind"]["enum"]
    report = schema("context-tier-3/import_report.schema.yaml")["properties"]["conflicts"]
    resolutions = report["items"]["properties"]["resolution"]["enum"]
    profiles = schema("context-tier-1/company.schema.yaml")["properties"]["profiles"]
    platforms = profiles["items"]["properties"]["platform"]["enum"]
    values = (common["status"]["enum"] + common["visibility"]["enum"] + common["origin"]["enum"]
              + kinds + resolutions + platforms)
    for value in values:
        assert f"`{value}`" in body, value


def test_intake_states_the_conflict_rule():
    _, body = skill("company-context-intake")
    assert "never overwrite" in body.lower()


def test_transpose_names_every_profile_enum_value():
    _, body = skill("company-context-transpose")
    props = load_yaml((ROOT / "targets" / "profiles" / "profile.schema.yaml").read_text())["properties"]
    target = props["targets"]["items"]["properties"]
    values = props["category"]["enum"] + props["status"]["enum"] + target["kind"]["enum"] + target["write_mode"]["enum"]
    for value in values:
        assert f"`{value}`" in body, value


def test_transpose_skill_names_no_vendor():
    _, body = skill("company-context-transpose")
    vendors = {p.name.split(".")[0] for p in (ROOT / "targets" / "profiles").glob("*.profile.yaml")}
    for vendor in vendors:
        assert vendor not in body.lower(), vendor
