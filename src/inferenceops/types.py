from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

type Role = Literal["system", "user", "assistant"]
type FinishReason = Literal["stop", "length", "content_filter", "other"]


class _StrictModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class ChatMessage(_StrictModel):
    role: Role
    content: str


class ChatRequest(_StrictModel):
    messages: list[ChatMessage] = Field(min_length=1)
    max_tokens: int = Field(gt=0, strict=True)
    temperature: float | None = Field(ge=0, le=2, default=None)


class Usage(_StrictModel):
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)


class ChatResponse(_StrictModel):
    content: str
    finish_reason: FinishReason
    usage: Usage
    provider: str
    model: str
