"""The source entity and the shared citation shape."""
import textwrap

from tools.schema_lib import load_schemas
from tools.validate_vault import validate_vault

S = load_schemas()


def put(root, rel, text):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip())


SOURCE = """
    ---
    type: source
    id: positioning-deck
    name: Positioning deck
    status: draft
    kind: pdf
    location: shared-drive/positioning-deck.pdf
    retrieved: 2026-12-02
    ---
    """


def test_valid_source_and_record_that_cites_it(tmp_path):
    put(tmp_path, "context-tier-3/sources/positioning-deck.md", SOURCE)
    put(tmp_path, "context-tier-1/personas/buyer.md", """
        ---
        type: persona
        id: buyer
        name: Buyer
        status: draft
        origin: import
        owner: product-marketing
        answered_by: Pat Example
        answered_on: 2026-12-02
        visibility: internal
        sources: [positioning-deck]
        ---
        """)
    assert validate_vault(tmp_path, S) == []


def test_record_citing_unknown_source_is_a_broken_reference(tmp_path):
    put(tmp_path, "context-tier-1/personas/buyer.md", """
        ---
        type: persona
        id: buyer
        name: Buyer
        status: draft
        sources: [nothing-here]
        ---
        """)
    assert any("broken reference source:nothing-here" in e for e in validate_vault(tmp_path, S))


def test_source_kind_must_be_known(tmp_path):
    put(tmp_path, "context-tier-3/sources/positioning-deck.md", SOURCE.replace("kind: pdf", "kind: carrier-pigeon"))
    assert any("carrier-pigeon" in e for e in validate_vault(tmp_path, S))


def test_citation_needs_something_to_point_at():
    citation = S["source"]["$defs"]["citation"]
    assert "anyOf" in citation
    assert {"source", "url", "document", "dated", "locator"} == set(citation["properties"])
