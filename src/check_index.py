from src.vector_store import get_collection


def main():
    collection = get_collection()

    result = collection.get(
        limit=1,
        include=["documents", "embeddings", "metadatas"],
    )

    print("Total records:", collection.count())
    print("Chunk ID:", result["ids"][0])
    print("Text:", result["documents"][0][:200])
    print("Metadata:", result["metadatas"][0])
    print("Embedding dimension:", len(result["embeddings"][0]))


if __name__ == "__main__":
    main()