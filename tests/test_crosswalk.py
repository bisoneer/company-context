from tools.check_crosswalk import check_crosswalk, uncovered

PATHS = {"persona.name", "persona.titles[]", "offering.summary", "persona.id"}


def doc(**over):
    d = {
        "tool": "t", "category": "abm", "research": "research/t.md", "verified": "2026-12-02",
        "targets": [{"id": "x", "kind": "form",
                     "fields": [{"tool_field": "F", "maps_to": ["persona.name"]}]}],
    }
    d.update(over)
    return d


def root(tmp_path):
    (tmp_path / "research").mkdir(exist_ok=True)
    (tmp_path / "research/t.md").write_text("x")
    return tmp_path


def test_valid_crosswalk_passes(tmp_path):
    assert check_crosswalk(doc(), PATHS, root(tmp_path)) == []


def test_unknown_schema_path_fails(tmp_path):
    d = doc()
    d["targets"][0]["fields"][0]["maps_to"] = ["persona.nope"]
    assert any("unknown schema path persona.nope" in e for e in check_crosswalk(d, PATHS, root(tmp_path)))


def test_empty_mapping_needs_a_reason(tmp_path):
    d = doc()
    d["targets"][0]["fields"][0]["maps_to"] = []
    assert any("unmapped_reason" in e for e in check_crosswalk(d, PATHS, root(tmp_path)))
    d["targets"][0]["fields"][0]["unmapped_reason"] = "tool asks for account data, not context"
    assert check_crosswalk(d, PATHS, root(tmp_path)) == []


def test_missing_research_file_fails(tmp_path):
    assert any("research file" in e for e in check_crosswalk(doc(), PATHS, tmp_path))


def test_bad_kind_and_date_fail(tmp_path):
    d = doc(verified="soon")
    d["targets"][0]["kind"] = "magic"
    errs = check_crosswalk(d, PATHS, root(tmp_path))
    assert any("verified" in e for e in errs) and any("kind" in e for e in errs)


def test_coverage_ignores_agent_crosswalks_and_exempt_patterns():
    docs = [doc(), doc(category="agent", targets=[{"id": "a", "kind": "agent-file",
            "fields": [{"tool_field": "all", "maps_to": ["offering.summary", "persona.titles[]"]}]}])]
    assert uncovered(docs, PATHS, ["*.id"]) == ["offering.summary", "persona.titles[]"]
