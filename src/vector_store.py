import chromadb

DB_PATH = "data/chroma"
COLLECTION_NAME = "company_knowledge"


def get_collection(path: str = DB_PATH):
    client = chromadb.PersistentClient(path=path)

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,
        configuration={"hnsw": {"space": "cosine"}},
    )


if __name__ == "__main__":
    collection = get_collection()

    print("Collection:", collection.name)
    print("Records:", collection.count())