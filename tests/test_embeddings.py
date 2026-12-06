from unittest.mock import Mock

import numpy as np
import pytest

from src.embeddings import (
    embed_passages,
    embed_query,
    validate_token_length,
)


@pytest.fixture
def model():
    model = Mock()
    model.max_seq_length = 512
    model.tokenizer.return_value = {
        "input_ids": [1, 2, 3]
    }
    return model


def test_embed_passages(model):
    model.encode.return_value = np.zeros((2, 384))

    result = embed_passages(model, ["Текст 1", "Текст 2"])

    model.encode.assert_called_once_with(
        ["passage: Текст 1", "passage: Текст 2"],
        normalize_embeddings=True,
    )

    assert result.shape == (2, 384)


def test_embed_query(model):
    model.encode.return_value = np.zeros(384)

    result = embed_query(model, "Как получить отпуск?")

    model.encode.assert_called_once_with(
        "query: Как получить отпуск?",
        normalize_embeddings=True,
    )

    assert result.shape == (384,)


def test_validate_token_length_valid(model):
    validate_token_length(model, "Короткий текст")


def test_validate_token_length_exceeded(model):
    model.tokenizer.return_value = {
        "input_ids": [1] * 513
    }

    with pytest.raises(ValueError):
        validate_token_length(model, "Длинный текст")


def test_oversized_query_not_encoded(model):
    model.tokenizer.return_value = {
        "input_ids": [1] * 513
    }

    with pytest.raises(ValueError):
        embed_query(model, "Длинный запрос")

    model.encode.assert_not_called()