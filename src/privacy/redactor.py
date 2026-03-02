"""PII redaction module for sensitive government data."""
from __future__ import annotations

import re


class PiiRedactor:
    """Redacts personally identifiable information from text."""

    _EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
    _SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
    _PHONE_RE = re.compile(r"\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b")

    def redact(self, text: str) -> str:
        """Remove PII patterns from input text."""
        text = self._EMAIL_RE.sub("[EMAIL_REDACTED]", text)
        text = self._SSN_RE.sub("[SSN_REDACTED]", text)
        text = self._PHONE_RE.sub("[PHONE_REDACTED]", text)
        return text
