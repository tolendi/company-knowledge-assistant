import httpx

class LLMClientError(Exception):
    """Base exception for LLM client errors."""


class LLMConnectionError(LLMClientError):
    """LLM server is unavailable."""


class LLMTimeoutError(LLMClientError):
    """LLM request timed out."""


class LLMResponseError(LLMClientError):
    """LLM returned an invalid response or HTTP error."""


BASE_URL = "http://localhost:1235/v1"
MODEL_NAME = "qwen3-4b"


def generate_response(
    messages: list[dict[str, str]],
    temperature: float = 0.2,
    max_tokens: int = 2048,
) -> str:
    """
    Send messages to the local LLM and return its response.
    """

    if not messages:
        raise ValueError("Messages cannot be empty.")

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    try:
        response = httpx.post(
            f"{BASE_URL}/chat/completions",
            json=payload,
            timeout=120.0,
        )
        response.raise_for_status()

    except httpx.TimeoutException as error:
        raise LLMTimeoutError(
            "LLM request timed out."
        ) from error

    except httpx.ConnectError as error:
        raise LLMConnectionError(
            "Cannot connect to LLM server."
        ) from error

    except httpx.RequestError as error:
        raise LLMConnectionError(
            f"LLM request failed: {error}"
        ) from error

    except httpx.HTTPStatusError as error:
        raise LLMResponseError(
            f"LLM server returned HTTP {error.response.status_code}."
        ) from error

    try:
        data = response.json()
        content = data["choices"][0]["message"]["content"]

    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise LLMResponseError(
            "LLM returned an invalid response."
        ) from error

    if not isinstance(content, str) or not content.strip():
        raise LLMResponseError(
            "LLM returned an empty response."
        )

    return content

