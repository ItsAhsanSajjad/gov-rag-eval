"""Tests for the PII redactor."""
from src.privacy.redactor import PiiRedactor


def test_redacts_email() -> None:
    r = PiiRedactor()
    assert "[EMAIL_REDACTED]" in r.redact("Contact john@gov.us")


def test_redacts_ssn() -> None:
    r = PiiRedactor()
    assert "[SSN_REDACTED]" in r.redact("SSN is 123-45-6789")


def test_preserves_clean_text() -> None:
    r = PiiRedactor()
    text = "Federal budget report 2025"
    assert r.redact(text) == text
