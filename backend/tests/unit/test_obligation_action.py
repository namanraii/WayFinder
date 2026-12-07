from app.services.heuristics import detect_obligation_action


def test_matches_plain_and_inflected_verbs():
    assert detect_obligation_action("You must respond in writing within 30 days.") == "respond in writing"
    assert detect_obligation_action("Tenant shall vacate the premises.") == "vacate"
    assert detect_obligation_action("Payment is due on the 1st.") == "pay"
    assert detect_obligation_action("Any objection must be raised promptly.") == "object"
    assert detect_obligation_action("Claims must be filed within one year.") == "file"
    assert detect_obligation_action("You may opt-out of arbitration.") == "opt out"


def test_ignores_verbs_inside_unrelated_words():
    assert detect_obligation_action("Update your profile settings.") is None
    assert detect_obligation_action("Keep your password secure.") is None
    assert detect_obligation_action("All correspondence is confidential.") is None
    assert detect_obligation_action("The objective of this agreement is cooperation.") is None


def test_skips_false_positive_and_finds_real_action():
    text = "Securely store your profile; you must notify us of any change."
    assert detect_obligation_action(text) == "notify"


def test_returns_none_without_action():
    assert detect_obligation_action("This agreement is governed by Delaware law.") is None
