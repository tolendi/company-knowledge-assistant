import json
from pathlib import Path

from src.embeddings import load_model, embed_passages
from src.vector_store import get_collection

CHUNKS_PATH = Path("data/processed/chunks.jsonl")


def load_chunks() -> list[dict]:
    with CHUNKS_PATH.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file]


def main():
    chunks = load_chunks()
    model = load_model()
    collection = get_collection()

    texts = [chunk["text"] for chunk in chunks]
    ids = [chunk["chunk_id"] for chunk in chunks]

    metadatas = [
        {
            "source": chunk["source"],
            "page": chunk["page"],
            "chunk_index": chunk["chunk_index"],
            "start_char": chunk["start_char"],
            "end_char": chunk["end_char"],
        }
        for chunk in chunks
    ]

    embeddings = embed_passages(model, texts)

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings.tolist(),
        metadatas=metadatas,
    )

    print("Processed chunks:", len(chunks))
    print("Embedding shape:", embeddings.shape)
    print("Indexed records:", collection.count())


if __name__ == "__main__":
    main()