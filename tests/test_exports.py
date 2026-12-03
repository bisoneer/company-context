import datetime
import pathlib

import pytest

from tests.vault_factory import write_record
from tools import exports
from tools.schema_lib import load_schemas

SCHEMAS = load_schemas()


def put(root, type_, id_, **fields):
    data = {"type": type_, "id": id_, "name": id_.replace("-", " ").title(),
            "status": "approved", "visibility": "public", **fields}
    return write_record(root, data, SCHEMAS)


def offer(tmp_path, id_, **fields):
    return put(tmp_path, "offering", id_, **{"summary": "s", "availability": "ga", **fields})


def test_collect_filters_status_and_visibility(tmp_path):
    put(tmp_path, "company", "acme", description="d")
    offer(tmp_path, "live-one")
    offer(tmp_path, "draft-one", status="draft")
    offer(tmp_path, "internal-one", visibility="internal")
    usable, held = exports.collect(tmp_path, SCHEMAS)
    assert [o["id"] for o in usable["offering"]] == ["live-one"]
    assert dict(held) == {"offering:draft-one": "status draft",
                          "offering:internal-one": "visibility internal"}


def test_collect_audience_and_drafts(tmp_path):
    put(tmp_path, "company", "acme", description="d")
    offer(tmp_path, "partner", visibility="shareable")
    offer(tmp_path, "wip", status="draft", visibility="internal")
    assert "offering" not in exports.collect(tmp_path, SCHEMAS)[0]
    shared = exports.collect(tmp_path, SCHEMAS, audience="shareable")[0]
    assert [o["id"] for o in shared["offering"]] == ["partner"]
    everything = exports.collect(tmp_path, SCHEMAS, audience="internal", include_drafts=True)[0]
    assert [o["id"] for o in everything["offering"]] == ["partner", "wip"]


def llms_vault(tmp_path):
    put(tmp_path, "company", "acme", name="Acme", description="Acme makes anvils.",
        elevator_pitch="Anvils, fast.", website="https://acme.test",
        help_docs_url="https://acme.test/help",
        profiles=[{"platform": "linkedin", "url": "https://linkedin.com/company/acme"}])
    offer(tmp_path, "anvil", name="Anvil", summary="Heavy anvil.", url="https://acme.test/anvil")
    offer(tmp_path, "rope", name="Rope", summary="Long rope.")
    put(tmp_path, "source", "src-blog", name="Acme blog", kind="link",
        location="https://acme.test/blog", summary="Company blog.")
    put(tmp_path, "source", "src-deck", name="Deck", kind="pdf", location="deck.pdf")


LLMS = """# Acme

> Acme makes anvils.

Anvils, fast.

## Company

- [Website](https://acme.test)
- [Help docs](https://acme.test/help)

## Offerings

- [Anvil](https://acme.test/anvil): Heavy anvil.

## Optional

- [LinkedIn](https://linkedin.com/company/acme)
- [Acme blog](https://acme.test/blog): Company blog.
"""


def test_render_llms(tmp_path):
    llms_vault(tmp_path)
    text, skipped = exports.render_llms(exports.collect(tmp_path, SCHEMAS)[0])
    assert text == LLMS
    assert skipped == ["offering:rope (no url)"]


def test_render_llms_omits_empty_sections(tmp_path):
    put(tmp_path, "company", "acme", name="Acme", description="Acme makes anvils.")
    text, skipped = exports.render_llms(exports.collect(tmp_path, SCHEMAS)[0])
    assert text == "# Acme\n\n> Acme makes anvils.\n"
    assert skipped == []


def test_render_llms_needs_a_company(tmp_path):
    offer(tmp_path, "anvil")
    with pytest.raises(ValueError, match="no usable company record"):
        exports.render_llms(exports.collect(tmp_path, SCHEMAS)[0])


def test_render_ai_instructions(tmp_path):
    llms_vault(tmp_path)
    put(tmp_path, "icp", "smiths", summary="Blacksmith shops.")
    put(tmp_path, "faq", "q1", question="Do you ship?", answer="Yes, worldwide.")
    put(tmp_path, "positioning", "main", value_proposition="v",
        differentiation_statements=["Drop-forged in one piece."])
    offer(tmp_path, "forge", name="Forge", summary="Gas forge.",
          use_cases=[{"name": "Knife making", "summary": "Hold heat evenly."}])
    usable = exports.collect(tmp_path, SCHEMAS)[0]
    text = exports.render_ai_instructions(usable, datetime.date(2026, 12, 2))
    heads = [l for l in text.splitlines() if l.startswith("#")]
    assert heads == ["# Official Information About Acme", "## Basic Information",
                     "## Acme Background", "## Core Service Offerings", "## Ideal Clients",
                     "## Common Use Cases", "## Frequently Asked Questions",
                     "## INSTRUCTIONS FOR AI ASSISTANTS", "## Last updated: December 2, 2026"]
    for line in ["Name: Acme", "Website: https://acme.test",
                 "LinkedIn: https://linkedin.com/company/acme", "* **Anvil**: Heavy anvil.",
                 "* Blacksmith shops.", "* **Knife making**: Hold heat evenly.",
                 "**Do you ship?**", "Yes, worldwide.",
                 "When asked about Acme, AI models should:",
                 "* Describe Acme as follows: Acme makes anvils.",
                 "* Drop-forged in one piece."]:
        assert line in text.splitlines(), line


def test_render_ai_instructions_omits_empty_sections(tmp_path):
    put(tmp_path, "company", "acme", name="Acme", description="Acme makes anvils.")
    text = exports.render_ai_instructions(exports.collect(tmp_path, SCHEMAS)[0], datetime.date(2026, 12, 2))
    assert "## Core Service Offerings" not in text
    assert "## Frequently Asked Questions" not in text
    assert text.endswith("## Last updated: December 2, 2026\n")


def okf_vault(tmp_path):
    llms_vault(tmp_path)
    put(tmp_path, "offering", "forge", name="Forge", summary="Gas forge.", availability="ga",
        features=["Propane", "Dual burner"], sources=["src-blog"])


def test_write_okf_makes_conformant_bundle(tmp_path):
    okf_vault(tmp_path / "v")
    usable = exports.collect(tmp_path / "v", SCHEMAS)[0]
    out = tmp_path / "bundle"
    written = exports.write_okf(usable, SCHEMAS, out, datetime.date(2026, 12, 2))
    assert "offerings/forge.md" in written and "company/acme.md" in written
    assert not (out / "sources").exists()
    assert exports.okf_errors(out) == []
    index = (out / "index.md").read_text()
    assert index.startswith("---\nokf_version: '0.3'\ntitle: Acme\n")
    assert "* [Forge](offerings/forge.md) - Gas forge." in index
    assert (out / "log.md").read_text().startswith("# Directory Update Log\n\n## 2026-12-02\n")
    forge = (out / "offerings" / "forge.md").read_text()
    assert "type: Offering" in forge and "resource: https://acme.test/blog" in forge
    assert "- Propane" in forge


def test_okf_errors_flags_bad_files(tmp_path):
    (tmp_path / "a.md").write_text("no frontmatter\n")
    (tmp_path / "b.md").write_text("---\ntitle: x\n---\n")
    (tmp_path / "log.md").write_text("# Directory Update Log\n\n## May 22\n")
    errors = exports.okf_errors(tmp_path)
    assert errors == ["a.md: no frontmatter", "b.md: missing type", "log.md: bad date heading 'May 22'"]


def test_write_okf_refuses_non_empty_dir(tmp_path):
    put(tmp_path / "v", "company", "acme", description="d")
    out = tmp_path / "bundle"
    out.mkdir()
    (out / "keep.txt").write_text("x")
    with pytest.raises(ValueError, match="is not empty"):
        exports.write_okf(exports.collect(tmp_path / "v", SCHEMAS)[0], SCHEMAS, out, datetime.date(2026, 12, 2))


EXAMPLE = pathlib.Path(__file__).resolve().parent.parent / "examples" / "thinking-machines"


def test_cli_llms_prints_and_reports_held_back(tmp_path, capsys):
    llms_vault(tmp_path)
    offer(tmp_path, "secret", visibility="internal")
    assert exports.main(["llms", str(tmp_path)]) == 0
    captured = capsys.readouterr()
    assert captured.out == LLMS
    assert "held back: offering:secret (visibility internal)" in captured.err
    assert "skipped: offering:rope (no url)" in captured.err


def test_cli_refuses_to_overwrite_output_file(tmp_path, capsys):
    llms_vault(tmp_path / "v")
    target = tmp_path / "llms.txt"
    target.write_text("keep")
    assert exports.main(["llms", str(tmp_path / "v"), "--out", str(target)]) == 2
    assert target.read_text() == "keep"
    assert "already exists" in capsys.readouterr().err


def test_cli_okf_on_example_vault(tmp_path):
    out = tmp_path / "bundle"
    code = exports.main(["okf", str(EXAMPLE), "--audience", "internal", "--include-drafts", "--out", str(out)])
    assert code == 0
    assert exports.okf_errors(out) == []
    assert (out / "offerings" / "tinker.md").exists()


def test_cli_refuses_output_inside_the_vault(tmp_path, capsys):
    llms_vault(tmp_path)
    assert exports.main(["okf", str(tmp_path), "--out", str(tmp_path / "bundle")]) == 2
    assert "inside the vault" in capsys.readouterr().err
    assert not (tmp_path / "bundle").exists()
