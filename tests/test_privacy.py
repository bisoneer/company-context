from tools.check_privacy import scan_text

FORBIDDEN = ["zzterm"]
EMAIL = "user" + "@" + "corp.io"
PATH = "/" + "home/someone/notes"


def kinds(text):
    return {kind for _, kind in scan_text(text, FORBIDDEN)}


def test_forbidden_term_is_caught_case_insensitively():
    assert kinds("We sell to ZZTerm customers") == {"forbidden-term"}


def test_email_is_caught():
    assert kinds(f"contact {EMAIL}") == {"email"}


def test_example_domain_email_is_allowed():
    assert kinds("contact name@example.com") == set()


def test_machine_path_is_caught():
    assert kinds(f"see {PATH}") == {"machine-path"}


def test_clean_text_passes():
    assert kinds("Personas map to offerings.") == set()
