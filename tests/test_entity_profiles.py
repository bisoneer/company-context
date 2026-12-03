"""Entity-level identity on the company record: the schema.org Organization fields."""
import pytest
import yaml

from tools.derive import derive, load_profile
from tools.schema_lib import load_schemas, record_dir
from tools.validate_vault import validate_vault

S = load_schemas()
PROPS = S["company"]["properties"]
CORE = ["legal_name", "founded", "profiles", "logo"]
EXTENDED = ["alternate_names", "identifiers", "contact"]


def check(tmp_path, **body):
    folder = tmp_path / record_dir(S["company"])
    folder.mkdir(parents=True, exist_ok=True)
    record = {"type": "company", "id": "co", "name": "Co", "status": "approved",
              "visibility": "shareable", "description": "Does a thing for someone.", **body}
    (folder / "co.md").write_text("---\n" + yaml.safe_dump(record, sort_keys=False) + "---\n")
    return validate_vault(tmp_path, S)


@pytest.mark.parametrize("name", CORE)
def test_identity_fields_are_core(name):
    assert PROPS[name]["x-tier"] == "core"


@pytest.mark.parametrize("name", EXTENDED)
def test_the_rest_is_extended(name):
    assert PROPS[name]["x-tier"] == "extended"


@pytest.mark.parametrize("value", ["2019", "2019-06", "2019-06-14"])
def test_founded_takes_a_year_month_or_date(tmp_path, value):
    assert check(tmp_path, founded=value) == []


@pytest.mark.parametrize("value", ["19", "June 2019", "2019-6", "2019-06-14T10:00"])
def test_founded_rejects_other_shapes(tmp_path, value):
    assert check(tmp_path, founded=value) != []


def test_profiles_take_a_known_platform_and_a_url(tmp_path):
    ok = [{"platform": "youtube", "url": "https://www.youtube.com/@co", "name": "Main channel"},
          {"platform": "youtube", "url": "https://www.youtube.com/@co-labs", "name": "Labs"},
          {"platform": "wikipedia", "url": "https://en.wikipedia.org/wiki/Co"}]
    assert check(tmp_path, profiles=ok) == []


@pytest.mark.parametrize("entry", [
    {"platform": "myspace", "url": "https://example.com/co"},
    {"platform": "linkedin", "url": "linkedin.com/company/co"},
    {"platform": "linkedin"},
    {"url": "https://example.com/co"},
])
def test_profiles_reject_a_bad_entry(tmp_path, entry):
    assert check(tmp_path, profiles=[entry]) != []


def test_every_platform_named_in_the_question_is_in_the_enum():
    enum = PROPS["profiles"]["items"]["properties"]["platform"]["enum"]
    for platform in ["linkedin", "x", "youtube", "wikipedia", "wikidata", "crunchbase", "g2"]:
        assert platform in enum
        assert platform in PROPS["profiles"]["x-ask"].lower() or platform == "x"


def test_logo_takes_a_url_and_rejects_a_path(tmp_path):
    assert check(tmp_path, logo="https://example.com/logo.png") == []
    assert check(tmp_path, logo="/assets/logo.png") != []


def test_identifiers_and_contact(tmp_path):
    assert check(tmp_path, identifiers=[{"scheme": "duns", "value": "150483782"}]) == []
    assert check(tmp_path, identifiers=[{"scheme": "ssn", "value": "1"}]) != []
    assert check(tmp_path, contact={"email": "hello@example.com", "telephone": "+1 512 555 0100"}) == []
    assert check(tmp_path, contact={"email": "not an email"}) != []


def test_schema_org_profile_fills_from_the_identity_fields(tmp_path):
    check(tmp_path, legal_name="Co, Inc.", alternate_names=["Co Software"], founded="2019",
          website="https://example.com/",
          profiles=[{"platform": "linkedin", "url": "https://www.linkedin.com/company/co"},
                    {"platform": "x", "url": "https://x.com/co"}])
    out = derive(tmp_path, load_profile("schema-org"), S)
    fields = {f["tool_field"]: f for t in out["targets"] for f in t["fields"]}
    for name in ["name", "legalName", "alternateName", "foundingDate", "url", "description"]:
        assert fields[name]["status"] == "filled", name
    assert len(fields["sameAs"]["values"]) == 2
    assert fields["logo"]["status"] == "empty"
    check(tmp_path, logo="https://example.com/logo.png")
    out = derive(tmp_path, load_profile("schema-org"), S)
    fields = {f["tool_field"]: f for t in out["targets"] for f in t["fields"]}
    assert fields["logo"]["status"] == "filled"
