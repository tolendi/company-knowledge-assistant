from sentence_transformers import SentenceTransformer
import numpy as np

MODEL_NAME = "intfloat/multilingual-e5-small"


def load_model() -> SentenceTransformer:
    return SentenceTransformer(MODEL_NAME, device="cpu")

def validate_token_length(
    model: SentenceTransformer,
    text: str,
) -> None:
    tokens = model.tokenizer(
        text,
        truncation=False,
        add_special_tokens=True,
    )["input_ids"]

    if len(tokens) > model.max_seq_length:
        raise ValueError(
            f"Text contains {len(tokens)} tokens. "
            f"Model limit: {model.max_seq_length}."
        )

def embed_passages(
    model: SentenceTransformer,
    texts: list[str],
) -> np.ndarray:
    passages = [f"passage: {text}" for text in texts]

    for passage in passages:
        validate_token_length(model, passage)

    return model.encode(
        passages,
        normalize_embeddings=True,
    )


def embed_query(
    model: SentenceTransformer,
    text: str,
) -> np.ndarray:
    query = f"query: {text}"

    validate_token_length(model, query)

    return model.encode(
        query,
        normalize_embeddings=True,
    )

if __name__ == "__main__":
    model = load_model()

    embedding = embed_query(model, "Как получить отпуск?")
    print("Valid embedding:", embedding.shape)

    try:
        embed_query(model, "отпуск " * 1000)
    except ValueError as error:
        print("Validation error:", error)