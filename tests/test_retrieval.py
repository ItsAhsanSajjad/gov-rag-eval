"""Tests for the retrieval engine."""
from src.retrieval.engine import RetrievalEngine


def test_search_returns_results() -> None:
    engine = RetrievalEngine()
    results = engine.search("budget")
    assert len(results) >= 1
    assert all("id" in doc for doc in results)


def test_search_respects_top_k() -> None:
    engine = RetrievalEngine()
    results = engine.search("policy", top_k=1)
    assert len(results) <= 1


def test_search_fallback_on_no_match() -> None:
    engine = RetrievalEngine()
    results = engine.search("xyznonexistent")
    assert len(results) >= 1  # Falls back to full store
