
from src.relevance import (
    DISTANCE_THRESHOLD,
    filter_relevant_results,
)


def test_keeps_results_below_threshold():
    results = [
        {"id": "1", "distance": 0.10},
        {"id": "2", "distance": 0.15},
        {"id": "3", "distance": 0.20},
    ]

    filtered = filter_relevant_results(results)

    assert [item["id"] for item in filtered] == ["1", "2"]


def test_keeps_result_equal_to_threshold():
    results = [
        {"id": "1", "distance": DISTANCE_THRESHOLD},
    ]

    filtered = filter_relevant_results(results)

    assert len(filtered) == 1


def test_returns_empty_list_when_no_results_are_relevant():
    results = [
        {"id": "1", "distance": 0.20},
        {"id": "2", "distance": 0.25},
    ]

    filtered = filter_relevant_results(results)

    assert filtered == []


def test_handles_empty_results():
    assert filter_relevant_results([]) == []
