import json
from pathlib import Path

from src.embeddings import load_model


def main():
    model = load_model()
    tokenizer = model.tokenizer
    max_length = model.max_seq_length

    path = Path("data/processed/chunks.jsonl")

    lengths = []
    oversized = []

    with path.open(encoding="utf-8") as file:
        for line in file:
            chunk = json.loads(line)
            text = f"passage: {chunk['text']}"

            tokens = tokenizer(
                text,
                truncation=False,
                add_special_tokens=True,
            )["input_ids"]

            length = len(tokens)
            lengths.append(length)

            if length > max_length:
                oversized.append(chunk["chunk_id"])

    print("Model limit:", max_length)
    print("Total chunks:", len(lengths))
    print("Min tokens:", min(lengths))
    print("Max tokens:", max(lengths))
    print("Average tokens:", round(sum(lengths) / len(lengths), 2))
    print("Oversized chunks:", len(oversized))
    print("Oversized IDs:", oversized)


if __name__ == "__main__":
    main()