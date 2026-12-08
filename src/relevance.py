DISTANCE_THRESHOLD = 0.17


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
