"""ICS export must escape TEXT values per RFC 5545 so calendar apps parse them."""
from app.services.deadline_tracker import _escape_ics_text


def test_escapes_commas_semicolons_and_backslashes():
    assert _escape_ics_text(r"Pay rent, fees; see C:\docs") == r"Pay rent\, fees\; see C:\\docs"


def test_newlines_become_literal_backslash_n():
    escaped = _escape_ics_text("line one\nline two\r\nline three\rend")
    assert escaped == r"line one\nline two\nline three\nend"
    assert "\n" not in escaped and "\r" not in escaped


def test_backslash_is_escaped_only_once():
    assert _escape_ics_text("a\\,b") == r"a\\\,b"
