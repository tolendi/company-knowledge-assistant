import httpx
import pytest

from src.llm_client import (
    generate_response,
    LLMConnectionError,
    LLMTimeoutError,
    LLMResponseError,
)


MESSAGES = [
    {"role": "user", "content": "Привет"}
]


def test_generate_response_handles_connection_error(monkeypatch):
    def mock_post(*args, **kwargs):
        raise httpx.ConnectError("Connection refused")

    monkeypatch.setattr("src.llm_client.httpx.post", mock_post)

    with pytest.raises(LLMConnectionError):
        generate_response(MESSAGES)


def test_generate_response_handles_timeout(monkeypatch):
    def mock_post(*args, **kwargs):
        raise httpx.TimeoutException("Request timed out")

    monkeypatch.setattr("src.llm_client.httpx.post", mock_post)

    with pytest.raises(LLMTimeoutError):
        generate_response(MESSAGES)


def test_generate_response_handles_http_error(monkeypatch):
    request = httpx.Request("POST", "http://localhost:1235/v1/chat/completions")
    response = httpx.Response(500, request=request)

    def mock_post(*args, **kwargs):
        return response

    monkeypatch.setattr("src.llm_client.httpx.post", mock_post)

    with pytest.raises(LLMResponseError):
        generate_response(MESSAGES)


def test_generate_response_handles_invalid_json(monkeypatch):
    class MockResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"unexpected": "response"}

    monkeypatch.setattr(
        "src.llm_client.httpx.post",
        lambda *args, **kwargs: MockResponse(),
    )

    with pytest.raises(LLMResponseError):
        generate_response(MESSAGES)


def test_generate_response_handles_empty_response(monkeypatch):
    class MockResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "choices": [
                    {"message": {"content": "   "}}
                ]
            }

    monkeypatch.setattr(
        "src.llm_client.httpx.post",
        lambda *args, **kwargs: MockResponse(),
    )

    with pytest.raises(LLMResponseError):
        generate_response(MESSAGES)


def test_generate_response_returns_content(monkeypatch):
    class MockResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "choices": [
                    {"message": {"content": "Тестовый ответ"}}
                ]
            }

    monkeypatch.setattr(
        "src.llm_client.httpx.post",
        lambda *args, **kwargs: MockResponse(),
    )

    result = generate_response(MESSAGES)

    assert result == "Тестовый ответ"