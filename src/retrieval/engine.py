"""Core retrieval engine for vector search."""
from __future__ import annotations


class RetrievalEngine:
    """Lightweight retrieval engine wrapping a vector store."""

    def __init__(self, index_name: str = "default") -> None:
        self.index_name = index_name
        self._store: list[dict[str, str]] = [
            {"id": "doc-001", "text": "Federal budget allocation policy 2025."},
            {"id": "doc-002", "text": "Data retention guidelines under FISMA."},
            {"id": "doc-003", "text": "AI risk management framework (NIST)."},
        ]

    def search(self, query: str, top_k: int = 5) -> list[dict[str, str]]:
        """Return top-k documents matching the query."""
        results = [
            doc for doc in self._store
            if any(w.lower() in doc["text"].lower() for w in query.split())
        ]
        if not results:
            results = self._store
        return results[:top_k]
