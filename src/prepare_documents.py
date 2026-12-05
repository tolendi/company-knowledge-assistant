import json
from dataclasses import asdict
from pathlib import Path

from src.document_loader import load_document
from src.chunker import chunk_documents


RAW_DIR = Path("data/raw")
OUTPUT_PATH = Path("data/processed/chunks.jsonl")

SUPPORTED_FORMATS = {".pdf", ".txt", ".md"}

CHUNK_SIZE = 800
OVERLAP = 150


def main():
    files = sorted(
        path
        for path in RAW_DIR.iterdir()
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    if not files:
        raise ValueError("No supported documents found")

    all_chunks = []
    total_documents = 0

    for path in files:
        documents = load_document(path)

        chunks = chunk_documents(
            documents,
            chunk_size=CHUNK_SIZE,
            overlap=OVERLAP,
        )

        for chunk in chunks:
            document = next(
                doc
                for doc in documents
                if doc.source == chunk.source
                and doc.page == chunk.page
            )

            if chunk.text != document.text[
                chunk.start_char:chunk.end_char
            ]:
                raise ValueError(
                    f"Invalid chunk positions: {chunk.chunk_id}"
                )

            if len(chunk.text) > CHUNK_SIZE:
                raise ValueError(
                    f"Chunk too long: {chunk.chunk_id}"
                )

        total_documents += len(documents)
        all_chunks.extend(chunks)

        print(
            f"{path.name}: "
            f"documents={len(documents)}, "
            f"chunks={len(chunks)}"
        )

    if not all_chunks:
        raise ValueError("No chunks generated")

    chunk_ids = {chunk.chunk_id for chunk in all_chunks}

    if len(chunk_ids) != len(all_chunks):
        raise ValueError("Duplicate chunk IDs found")

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:
        for chunk in all_chunks:
            record = json.dumps(
                asdict(chunk),
                ensure_ascii=False,
            )

            file.write(record + "\n")

    print("\n=== SUMMARY ===")
    print("Files:", len(files))
    print("Documents:", total_documents)
    print("Chunks:", len(all_chunks))
    print("Unique IDs:", len(chunk_ids))

    lengths = [len(chunk.text) for chunk in all_chunks]

    print("Min chunk length:", min(lengths))
    print("Max chunk length:", max(lengths))
    print("Avg chunk length:", round(
        sum(lengths) / len(lengths), 2
    ))
    print("Saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    main()