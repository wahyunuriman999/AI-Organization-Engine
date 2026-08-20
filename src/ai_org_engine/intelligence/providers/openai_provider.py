# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
OpenAI provider — calls the real OpenAI Chat Completions API via httpx.
Set OPENAI_API_KEY env var. Supports structured output via JSON mode.
"""
import os
import json
import logging
from typing import List, AsyncIterator
from ..provider import LLMProvider, Message, LLMResponse

logger = logging.getLogger(__name__)

_OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"
_MAX_TOKENS_DEFAULT = 4096


class OpenAIProvider(LLMProvider):
    """
    Real OpenAI Chat Completions API integration.

    Environment variables:
        OPENAI_API_KEY   — required for live calls
        OPENAI_MODEL     — optional override (default: gpt-4o)
        OPENAI_BASE_URL  — optional for Azure/proxy (default: OpenAI API)
    """

    def __init__(self, model_name: str | None = None) -> None:
        import httpx
        self._model_name = model_name or os.getenv("OPENAI_MODEL", "gpt-4o")
        self._api_key = os.getenv("OPENAI_API_KEY", "")
        self._base_url = os.getenv("OPENAI_BASE_URL", _OPENAI_API_URL)
        self._client = httpx.AsyncClient(timeout=120.0)

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def capabilities(self) -> List[str]:
        return ["reasoning", "coding", "vision", "analysis"]

    def _build_headers(self) -> dict:
        if not self._api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is not set. "
                "Export it or use MockProvider for offline development."
            )
        return {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

    def _messages_to_openai(self, messages: List[Message]) -> list:
        return [{"role": m.role, "content": m.content} for m in messages]

    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse:
        headers = self._build_headers()
        payload = {
            "model": self._model_name,
            "messages": self._messages_to_openai(messages),
            "max_tokens": kwargs.get("max_tokens", _MAX_TOKENS_DEFAULT),
            "temperature": kwargs.get("temperature", 0.7),
        }

        response = await self._client.post(self._base_url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

        choice = data["choices"][0]
        usage = data.get("usage", {})
        return LLMResponse(
            content=choice["message"]["content"],
            model=data.get("model", self._model_name),
            usage={
                "input_tokens": usage.get("prompt_tokens", 0),
                "output_tokens": usage.get("completion_tokens", 0),
            },
            finish_reason=choice.get("finish_reason", "stop"),
        )

    async def generate_structured(self, messages: List[Message], response_schema: dict) -> dict:
        """Uses OpenAI JSON mode (response_format: json_object) for reliable JSON output."""
        headers = self._build_headers()
        schema_instruction = (
            f"\n\nRespond ONLY with valid JSON matching this schema:\n{json.dumps(response_schema, indent=2)}"
        )
        augmented = list(messages)
        if augmented and augmented[-1].role == "user":
            augmented[-1] = Message(role="user", content=augmented[-1].content + schema_instruction)
        else:
            augmented.append(Message(role="user", content=schema_instruction))

        payload = {
            "model": self._model_name,
            "messages": self._messages_to_openai(augmented),
            "max_tokens": _MAX_TOKENS_DEFAULT,
            "response_format": {"type": "json_object"},
        }
        response = await self._client.post(self._base_url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return json.loads(data["choices"][0]["message"]["content"])

    async def stream(self, messages: List[Message], **kwargs) -> AsyncIterator[str]:
        headers = self._build_headers()
        payload = {
            "model": self._model_name,
            "messages": self._messages_to_openai(messages),
            "max_tokens": kwargs.get("max_tokens", _MAX_TOKENS_DEFAULT),
            "stream": True,
        }

        async with self._client.stream("POST", self._base_url, headers=headers, json=payload) as response:
            response.raise_for_status()
            async for line in response.aiter_lines():
                if not line.startswith("data: "):
                    continue
                raw = line[6:]
                if raw == "[DONE]":
                    break
                try:
                    event = json.loads(raw)
                    delta = event["choices"][0].get("delta", {})
                    if "content" in delta and delta["content"]:
                        yield delta["content"]
                except (json.JSONDecodeError, KeyError):
                    continue
