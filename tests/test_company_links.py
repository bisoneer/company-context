"""Company links and places: help docs, a comprehensive FAQ document, and offices."""
import pytest
import yaml

from tools.schema_lib import load_schemas, record_dir
from tools.validate_vault import validate_vault

S = load_schemas()
PROPS = S["company"]["properties"]


def check(tmp_path, **body):
    folder = tmp_path / record_dir(S["company"])
    folder.mkdir(parents=True, exist_ok=True)
    record = {"type": "company", "id": "co", "name": "Co", "status": "draft",
              "description": "Does a thing for someone.", **body}
    (folder / "co.md").write_text("---\n" + yaml.safe_dump(record, sort_keys=False) + "---\n")
    return validate_vault(tmp_path, S)


def office(**over):
    return {"kind": "headquarters", "address": {"city": "Austin", "country": "US"}} | over


@pytest.mark.parametrize("name", ["help_docs_url", "faq_url"])
def test_link_fields_exist_and_are_extended(name):
    assert PROPS[name]["x-tier"] == "extended"
    assert PROPS[name]["kind"] == "text"


@pytest.mark.parametrize("name", ["help_docs_url", "faq_url"])
def test_links_accept_a_url_and_reject_anything_else(tmp_path, name):
    assert check(tmp_path, **{name: "https://example.com/help"}) == []
    assert check(tmp_path, **{name: "see the help center"}) != []


def test_the_faq_link_is_distinct_from_faq_records():
    assert "faq_url" in PROPS and S["faq"]["x-dir"] == "faqs"
    assert "document" in PROPS["faq_url"]["description"].lower()


def test_locations_is_a_structured_extended_list():
    assert PROPS["locations"]["kind"] == "structured"
    assert PROPS["locations"]["x-tier"] == "extended"


def test_a_headquarters_and_branches_validate(tmp_path):
    body = {"locations": [
        office(name="Main office", address={"street": "1 Example St", "city": "Austin", "region": "TX",
                                            "postal_code": "78701", "country": "US"},
               timezone="America/Chicago", url="https://example.com/austin", notes="Open to visitors."),
        office(kind="branch", name="London", address={"city": "London", "country": "GB"}),
        office(kind="remote-hub", name="Remote", address={"country": "CA"}),
    ]}
    assert check(tmp_path, **body) == []


@pytest.mark.parametrize("kind", ["headquarters", "branch", "regional-hq", "office", "remote-hub", "other"])
def test_every_listed_kind_is_accepted(tmp_path, kind):
    assert check(tmp_path, locations=[office(kind=kind)]) == []


def test_unknown_kind_is_rejected(tmp_path):
    assert check(tmp_path, locations=[office(kind="castle")]) != []


def test_kind_is_required(tmp_path):
    loc = office()
    del loc["kind"]
    assert check(tmp_path, locations=[loc]) != []


def test_an_address_needs_a_country(tmp_path):
    assert check(tmp_path, locations=[office(address={"city": "Austin"})]) != []


def test_a_location_with_only_a_link_is_valid(tmp_path):
    assert check(tmp_path, locations=[{"kind": "headquarters", "url": "https://example.com/offices"}]) == []


def test_a_location_with_neither_address_nor_link_is_rejected(tmp_path):
    assert check(tmp_path, locations=[{"kind": "branch", "name": "Nowhere"}]) != []


def test_unknown_address_and_location_keys_are_rejected(tmp_path):
    assert check(tmp_path, locations=[office(floor=3)]) != []
    assert check(tmp_path, locations=[office(address={"country": "US", "suite": "4"})]) != []


def test_only_one_headquarters_per_company(tmp_path):
    assert check(tmp_path, locations=[office(name="A")]) == []
    assert check(tmp_path, locations=[office(name="A"), office(name="B")]) != []
    assert check(tmp_path, locations=[office(name="A"), office(kind="branch", name="B")]) == []


def test_a_location_url_must_be_a_url(tmp_path):
    assert check(tmp_path, locations=[office(url="nope")]) != []
