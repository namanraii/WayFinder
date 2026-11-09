"""Deadline phrasing coverage for heuristics.extract_deadline."""
import pytest

from app.services import heuristics as hz


@pytest.mark.parametrize("text, expected", [
    ("You must respond in writing within 21 days of this notice.",
     ("21 days of this notice", 21)),
    ("Invoices must be disputed within 10 business days.",
     ("10 business days", 10)),
    # Contract drafting style: number spelled out with numerals in brackets.
    ("Tenant shall vacate within thirty (30) days of service.",
     ("30 days of service", 30)),
    ("Contractor may object within ten (10) business days of delivery.",
     ("10 business days of delivery", 10)),
    ("Notify us within (14) calendar days.", ("14 calendar days", 14)),
    # Singular "day" used to be missed entirely.
    ("Payment is due within 1 business day of the invoice.",
     ("1 business day of the invoice", 1)),
    ("Respond within 1 day.", ("1 day", 1)),
])
def test_extract_deadline_phrasings(text, expected):
    assert hz.extract_deadline(text) == expected


@pytest.mark.parametrize("text", [
    "No deadline is stated in this clause.",
    "Within reason, the parties will cooperate.",
    "Delivery within 30 daysofmonth is not a real phrase.",
])
def test_extract_deadline_none(text):
    assert hz.extract_deadline(text) is None
