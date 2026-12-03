import subprocess
import sys

import pytest

from tests.vault_factory import build_vault, record, write_record
from tools.check_sources import check_sources, main
from tools.schema_lib import ROOT, load_schemas

S = load_schemas()
FOUNDATION = ["source", "persona", "offering", "icp", "company"]


def vault(tmp_path, extra=(), entities=FOUNDATION):
    build_vault(tmp_path, entities)
    for data in extra:
        write_record(tmp_path, data, S)
    return tmp_path


def sourced(entity, **fields):
    """A sample record that cites the sample source and says it came from an import."""
    return record(entity, S) | {"origin": "import", "sources": ["sample-source"]} | fields


def test_clean_vault_has_no_problems(tmp_path):
    errors, warnings = check_sources(vault(tmp_path, [sourced("persona")]), S)
    assert errors == [] and warnings == []


def test_import_without_a_source_is_an_error(tmp_path):
    errors, _ = check_sources(vault(tmp_path, [sourced("persona", sources=[])]), S)
    assert errors == ["context-tier-1/personas/sample-persona.md: origin is import but no sources"]


def test_import_with_no_sources_field_is_an_error(tmp_path):
    data = sourced("persona")
    del data["sources"]
    errors, _ = check_sources(vault(tmp_path, [data]), S)
    assert any("no sources" in e for e in errors)


def test_human_and_agent_records_need_no_source(tmp_path):
    for origin in ("human", "agent"):
        data = record("persona", S) | {"origin": origin}
        assert check_sources(vault(tmp_path, [data]), S)[0] == []


def test_unused_source_is_a_warning(tmp_path):
    _, warnings = check_sources(vault(tmp_path), S)
    assert warnings == ["context-tier-3/sources/sample-source.md: no record cites this source"]


def test_a_source_cited_in_a_citation_is_used(tmp_path):
    root = vault(tmp_path, entities=FOUNDATION + ["stat"])
    assert check_sources(root, S)[1] == []


def test_a_source_cited_by_sources_is_used(tmp_path):
    assert check_sources(vault(tmp_path, [sourced("persona")]), S)[1] == []


def test_deprecated_records_are_still_checked(tmp_path):
    data = sourced("persona", sources=[], status="deprecated")
    assert check_sources(vault(tmp_path, [data]), S)[0] != []


def import_report(**fields):
    base = record("import_report", S)
    base.update(fields)
    return base


def test_report_mapped_records_must_cite_the_report_source(tmp_path):
    other = {"type": "source", "id": "other", "name": "Other", "status": "draft",
             "kind": "link", "location": "https://example.com/other"}
    root = vault(tmp_path, [other, sourced("persona", sources=["other"]), import_report()])
    errors, _ = check_sources(root, S)
    assert errors == ["context-tier-3/import-reports/sample-import-report.md: mapped persona:sample-persona does not cite sample-source"]


def test_report_mapped_records_that_cite_the_source_pass(tmp_path):
    root = vault(tmp_path, [sourced("persona"), import_report()])
    assert check_sources(root, S)[0] == []


def test_pending_conflict_is_a_warning(tmp_path):
    conflict = {"type": "persona", "id": "sample-persona", "summary": "Titles differ.", "resolution": "pending"}
    root = vault(tmp_path, [sourced("persona"), import_report(conflicts=[conflict])])
    assert check_sources(root, S)[1] == ["context-tier-3/import-reports/sample-import-report.md: pending conflict on persona:sample-persona"]


def test_resolved_conflict_is_not_a_warning(tmp_path):
    conflict = {"type": "persona", "id": "sample-persona", "summary": "Titles differ.", "resolution": "kept-existing"}
    root = vault(tmp_path, [sourced("persona"), import_report(conflicts=[conflict])])
    assert check_sources(root, S)[1] == []


def test_exit_codes(tmp_path):
    root = vault(tmp_path)
    assert main([str(root)]) == 0
    assert main([str(root), "--strict"]) == 1
    write_record(root, sourced("persona", sources=[]), S)
    assert main([str(root)]) == 1


def test_cli_runs_as_a_module(tmp_path):
    out = subprocess.run([sys.executable, "-m", "tools.check_sources", str(vault(tmp_path, [sourced("persona")]))],
                         cwd=ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
