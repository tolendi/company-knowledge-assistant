from src.config import DISTANCE_THRESHOLD

def filter_relevant_results(
    results: list[dict],
) -> list[dict]:
    """
    Keep only chunks within the relevance distance threshold.
    """

    return [
        result
        for result in results
        if result["distance"] <= DISTANCE_THRESHOLD
    ]
