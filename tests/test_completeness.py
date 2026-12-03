import subprocess
import sys

from tests.vault_factory import build_vault, record, write_record
from tools.completeness import completeness, main
from tools.manifest import load_manifest
from tools.schema_lib import ROOT, load_schemas

S = load_schemas()
M = load_manifest()
CORE = ["company", "offering", "icp", "persona"]


def report(vault):
    return completeness(vault, S, M)


def test_empty_vault_is_zero_everywhere(tmp_path):
    r = report(tmp_path)
    assert {t: r["tiers"][t]["percent"] for t in r["tiers"]} == {"core": 0, "recommended": 0, "advanced": 0}
    assert all(role["covered"] == 0 for role in r["roles"].values())


def test_core_only_vault_is_complete_for_core_only(tmp_path):
    build_vault(tmp_path, CORE)
    r = report(tmp_path)
    assert r["tiers"]["core"]["percent"] == 100
    assert r["tiers"]["recommended"]["percent"] == 0
    assert r["missing_core_fields"] == []


def test_full_vault_is_complete_everywhere(tmp_path):
    build_vault(tmp_path)
    r = report(tmp_path)
    assert {t: r["tiers"][t]["percent"] for t in r["tiers"]} == {"core": 100, "recommended": 100, "advanced": 100}
    assert all(role["missing"] == [] for role in r["roles"].values())


def test_partial_percent_is_rounded_down(tmp_path):
    build_vault(tmp_path, ["company", "persona", "icp"])
    assert report(tmp_path)["tiers"]["core"]["percent"] == 75


def test_missing_core_field_is_named(tmp_path):
    build_vault(tmp_path, CORE)
    data = record("persona", S)
    del data["pain_points"]
    write_record(tmp_path, data, S)
    assert report(tmp_path)["missing_core_fields"] == ["context-tier-1/personas/sample-persona.md: pain_points"]


def test_empty_core_field_counts_as_missing(tmp_path):
    build_vault(tmp_path, CORE)
    write_record(tmp_path, record("persona", S) | {"titles": []}, S)
    assert report(tmp_path)["missing_core_fields"] == ["context-tier-1/personas/sample-persona.md: titles"]


def test_deprecated_records_do_not_count(tmp_path):
    build_vault(tmp_path, CORE)
    write_record(tmp_path, record("persona", S) | {"status": "deprecated"}, S)
    assert report(tmp_path)["tiers"]["core"]["percent"] == 75


def test_roles_report_what_they_still_owe(tmp_path):
    build_vault(tmp_path, ["offering", "persona", "icp"])
    pm = report(tmp_path)["roles"]["product-marketing"]
    assert "positioning" in pm["missing"] and "offering" not in pm["missing"]
    assert pm["covered"] + len(pm["missing"]) == pm["total"]


def test_vault_manifest_is_used_when_present(tmp_path):
    import yaml
    custom = load_manifest()
    custom["roles"] = [{"id": "everyone", "name": "Everyone", "owns": CORE}]
    (tmp_path / "context.yaml").write_text(yaml.safe_dump(custom))
    assert list(report(tmp_path)["roles"]) == ["everyone"]


def test_reporting_always_exits_zero(tmp_path, capsys):
    assert main([str(tmp_path)]) == 0
    assert "core" in capsys.readouterr().out


def test_strict_core_fails_on_an_empty_vault(tmp_path):
    assert main([str(tmp_path), "--tier", "core", "--strict"]) == 1


def test_strict_core_passes_on_a_complete_core(tmp_path):
    build_vault(tmp_path, CORE)
    assert main([str(tmp_path), "--tier", "core", "--strict"]) == 0


def test_strict_core_fails_on_a_missing_core_field(tmp_path):
    build_vault(tmp_path, CORE)
    data = record("icp", S)
    del data["summary"]
    write_record(tmp_path, data, S)
    assert main([str(tmp_path), "--tier", "core", "--strict"]) == 1


def test_tier_is_cumulative(tmp_path):
    build_vault(tmp_path, CORE)
    assert main([str(tmp_path), "--tier", "recommended", "--strict"]) == 1


def test_cli_runs_as_a_module(tmp_path):
    build_vault(tmp_path, CORE)
    out = subprocess.run([sys.executable, "-m", "tools.completeness", str(tmp_path), "--tier", "core", "--strict"],
                         cwd=ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
