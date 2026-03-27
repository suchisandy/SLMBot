from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class CallStartResponse(BaseModel):
    call_id: str


class MessageRequest(BaseModel):
    text: str = Field(min_length=1)


class MessageResponse(BaseModel):
    call_id: str
    answer: str
    confidence: float
    intent: str
    sentiment: Literal["neutral", "positive", "negative"]
    escalation: bool
    sources: list[dict[str, Any]]


class KnowledgeIngestTextRequest(BaseModel):
    source_name: str
    text: str = Field(min_length=1)


class KnowledgeIngestUrlRequest(BaseModel):
    source_name: str
    url: str


class KnowledgeIngestResponse(BaseModel):
    source_id: str
    chunks_indexed: int


class CallDetailResponse(BaseModel):
    call_id: str
    created_at: str
    messages: list[dict[str, Any]]
