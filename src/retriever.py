
from typing import Any

from sentence_transformers import SentenceTransformer

from src.embeddings import embed_query
from src.vector_store import get_collection


def search(
    query: str,
    k: int,
    model: SentenceTransformer,
    collection: Any,
) -> list[dict]:
    """
    Find the k most relevant chunks for a user query.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if k <= 0:
        raise ValueError("k must be greater than zero.")

    if collection.count() == 0:
        return []

    query_embedding = embed_query(model, query)

    results = collection.query(
        query_embeddings=[list(map(float, query_embedding))],
        n_results=k,
        include=["documents", "metadatas", "distances"],
    )

    matches = []

    for i in range(len(results["ids"][0])):
        matches.append(
            {
                "id": results["ids"][0][i],
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i],
            }
        )

    return matches
