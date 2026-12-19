import pytest
from pydantic import ValidationError

from inferenceops.types import ChatMessage, ChatRequest, ChatResponse, Usage

VALID_REQUEST: dict[str, object] = {
    "messages": [{"role": "user", "content": "hi"}],
    "max_tokens": 64,
}

VALID_RESPONSE: dict[str, object] = {
    "content": "hhhhhhhh",
    "finish_reason": "stop",
    "usage": {"input_tokens": 1, "output_tokens": 1},
    "provider": "openai-mini",
    "model": "xxxxx",
}


def test_valid_message() -> None:
    message = ChatMessage(role="system", content="hi")
    assert message.role == "system"
    assert message.content == "hi"


def test_invalid_role_rejected() -> None:
    with pytest.raises(ValidationError):
        ChatMessage(role="tool", content="hi")  # type: ignore[arg-type]


def test_valid_request_defaults() -> None:
    request = ChatRequest.model_validate(VALID_REQUEST)
    assert request.max_tokens == 64
    assert request.temperature is None
    assert request.messages[0] == ChatMessage(role="user", content="hi")


@pytest.mark.parametrize("temperature", [0, 2])
def test_temperature_boundaries_accepted(temperature: float) -> None:
    request = ChatRequest.model_validate(VALID_REQUEST | {"temperature": temperature})
    assert request.temperature == temperature


@pytest.mark.parametrize(
    "overrides",
    [
        {"messages": []},
        {"max_tokens": 0},
        {"temperature": 2.5},
        {"temprature": 0.5},
    ],
    ids=["empty-messages", "zero-max-tokens", "temp-too-high", "typo"],
)
def test_invalid_request_rejected(overrides: dict[str, object]) -> None:
    with pytest.raises(ValidationError):
        ChatRequest.model_validate(VALID_REQUEST | overrides)


def test_valid_response_defaults() -> None:
    response = ChatResponse.model_validate(VALID_RESPONSE)
    assert response.content == "hhhhhhhh"
    assert response.finish_reason == "stop"
    assert response.usage == Usage(input_tokens=1, output_tokens=1)
    assert response.provider == "openai-mini"
    assert response.model == "xxxxx"


@pytest.mark.parametrize(
    "override",
    [
        {"finish_reason": "tool_calls"},
        {"usage": {"input_tokens": -1, "output_tokens": 1}},
    ],
    ids=["bad-finish-reason", "input-token-too-low"],
)
def test_invalid_response_rejected(override: dict[str, object]) -> None:
    with pytest.raises(ValidationError):
        ChatResponse.model_validate(VALID_RESPONSE | override)


def test_zero_tokens_accepted() -> None:
    response = ChatResponse.model_validate(
        VALID_RESPONSE | {"usage": {"input_tokens": 0, "output_tokens": 0}}
    )
    assert response.usage.input_tokens == 0
    assert response.usage.output_tokens == 0


def test_response_is_frozen() -> None:
    response = ChatResponse.model_validate(VALID_RESPONSE)
    with pytest.raises(ValidationError):
        response.content = "xxx"  # type: ignore[misc]
