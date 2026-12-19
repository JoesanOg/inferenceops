import asyncio

from inferenceops.providers.base import Provider
from inferenceops.types import ChatMessage, ChatRequest, ChatResponse, Usage


class FakeProvider:
    name = "fake"

    async def chat(self, request: ChatRequest) -> ChatResponse:
        return ChatResponse(
            content="chat response content",
            finish_reason="stop",
            usage=Usage(input_tokens=1, output_tokens=1),
            provider=self.name,
            model="openaimini",
        )

    async def health(self) -> bool:
        return True

    async def aclose(self) -> None:
        return


class FakeProviderNameOnly:
    name = "fake"

    async def chat(self, request: ChatRequest) -> ChatResponse:
        return ChatResponse(
            content="chat response content",
            finish_reason="stop",
            usage=Usage(input_tokens=1, output_tokens=1),
            provider="openai",
            model="openaimini",
        )


def test_fake_provider_is_provider() -> None:
    assert isinstance(FakeProvider(), Provider)


def test_fake_provider_name_only_is_not_provider() -> None:
    assert not isinstance(FakeProviderNameOnly(), Provider)


def test_chat_on_fake() -> None:
    fake_provider_result = asyncio.run(
        FakeProvider().chat(
            ChatRequest(
                messages=[ChatMessage(role="system", content="content")],
                max_tokens=1,
                temperature=0.5,
            )
        )
    )
    assert fake_provider_result.content == "chat response content"
    assert fake_provider_result.provider == "fake"
