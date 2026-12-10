import numpy as np
import pytest

from src.retriever import search


class FakeCollection:
    def __init__(self, count=1):
        self.records_count = count

    def count(self):
        return self.records_count

    def query(self, **kwargs):
        return {
            "ids": [["chunk_001"]],
            "documents": [["Текст найденного фрагмента"]],
            "metadatas": [[{
                "source": "labor_code.pdf",
                "page": 10,
            }]],
            "distances": [[0.15]],
        }


def test_search_returns_chunks(monkeypatch):
    monkeypatch.setattr(
        "src.retriever.embed_query",
        lambda model, query: np.array([0.1, 0.2, 0.3]),
    )

    collection = FakeCollection()

    results = search(
        query="Как предоставляется отпуск?",
        k=5,
        model=None,
        collection=collection,
    )

    assert len(results) == 1
    assert results[0]["id"] == "chunk_001"
    assert results[0]["text"] == "Текст найденного фрагмента"
    assert results[0]["metadata"]["page"] == 10
    assert results[0]["distance"] == 0.15


def test_search_rejects_empty_query():
    with pytest.raises(ValueError):
        search("", 5, None, FakeCollection())


def test_search_rejects_invalid_k():
    with pytest.raises(ValueError):
        search("Вопрос", 0, None, FakeCollection())


def test_search_returns_empty_for_empty_collection():
    results = search(
        query="Вопрос",
        k=5,
        model=None,
        collection=FakeCollection(count=0),
    )

    assert results == []
