from tools.schema_lib import ROOT, parse_note

REQUIRED = {"tool", "vendor_url", "category", "retrieved", "status", "sources"}
SOURCE_TYPES = {"public-docs", "help-center", "api", "admin-ui"}


def notes():
    return [p for p in sorted((ROOT / "targets" / "research").glob("*.md")) if p.name != "README.md"]


def test_research_notes_have_required_metadata_and_sections():
    for p in notes():
        fm, body = parse_note(p)
        assert fm and REQUIRED <= set(fm), p.name
        assert fm["status"] in {"verified", "partial", "unverified"}, p.name
        assert fm["sources"], p.name
        for s in fm["sources"]:
            assert s["url"].startswith("https://") and s["type"] in SOURCE_TYPES, p.name
        for heading in ("## How context gets in", "## Inputs", "## Not found"):
            assert heading in body, f"{p.name}: {heading}"
