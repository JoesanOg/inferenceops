from typing import Protocol, runtime_checkable

from inferenceops.types import ChatRequest, ChatResponse


@runtime_checkable
class Provider(Protocol):
    name: str

    async def chat(self, request: ChatRequest) -> ChatResponse: ...

    async def health(self) -> bool: ...

    async def aclose(self) -> None: ...
