import importlib
import re

import pytest

from tools.schema_lib import ROOT

AGENTS = (ROOT / "AGENTS.md").read_text()
PLAYBOOK = ROOT / "onboarding" / "interview"
STEPS = ["README.md", "import.md"]


def test_agents_md_names_the_vault_rule():
    assert "separate" in AGENTS and "vault" in AGENTS
    assert "never" in AGENTS.lower() and "company" in AGENTS.lower()


def test_agents_md_points_at_the_interview_and_the_manifest():
    for target in ["onboarding/interview/README.md", "context.yaml", "onboarding/questions/"]:
        assert target in AGENTS


@pytest.mark.parametrize("module", sorted(set(re.findall(r"python -m (tools\.\w+)", AGENTS))))
def test_every_command_agents_md_names_exists(module):
    importlib.import_module(module)


def test_agents_md_names_the_validator_and_completeness_commands():
    assert "tools.validate_vault" in AGENTS
    assert "tools.completeness" in AGENTS


@pytest.mark.parametrize("name", STEPS)
def test_playbook_file_exists(name):
    assert (PLAYBOOK / name).exists()


def test_every_relative_link_in_the_docs_resolves():
    for doc in [ROOT / "AGENTS.md", *PLAYBOOK.glob("*.md")]:
        for link in re.findall(r"\]\(([^)#]+)\)", doc.read_text()):
            if not link.startswith("http"):
                assert (doc.parent / link).exists(), (doc.name, link)


def test_playbook_covers_the_five_interview_steps():
    text = (PLAYBOOK / "README.md").read_text().lower()
    for phrase in ["which role", "existing material", "tier order", "read back", "valid finish"]:
        assert phrase in text, phrase


def test_playbook_says_conflicts_go_to_review_not_overwrite():
    text = (PLAYBOOK / "README.md").read_text().lower()
    assert "in-review" in text and "never overwrite" in text


def test_playbook_says_how_to_handle_a_pasted_design_prompt():
    text = (PLAYBOOK / "README.md").read_text() + (PLAYBOOK / "import.md").read_text()
    assert "design_brief" in text and "verbatim" in text
