# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
Anthropic provider — calls the real Anthropic Messages API via httpx.
Set ANTHROPIC_API_KEY env var. If absent, falls back to mock to allow
tests and local dev to run without an API key.
"""
import os
import json
import logging
from typing import List, AsyncIterator
from ..provider import LLMProvider, Message, LLMResponse

logger = logging.getLogger(__name__)

_ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"
_ANTHROPIC_VERSION = "2023-06-01"
_MAX_TOKENS_DEFAULT = 4096


class AnthropicProvider(LLMProvider):
    """
    Real Anthropic Messages API integration.

    Environment variables:
        ANTHROPIC_API_KEY  — required for live calls
        ANTHROPIC_MODEL    — optional override (default: claude-sonnet-4-5)
    """

    def __init__(self, model_name: str | None = None) -> None:
        import httpx
        self._model_name = model_name or os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-5")
        self._api_key = os.getenv("ANTHROPIC_API_KEY", "")
        self._client = httpx.AsyncClient(timeout=120.0)

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def capabilities(self) -> List[str]:
        return ["reasoning", "coding", "analysis", "planning"]

    def _build_headers(self) -> dict:
        if not self._api_key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY is not set. "
                "Export it or use MockProvider for offline development."
            )
        return {
            "x-api-key": self._api_key,
            "anthropic-version": _ANTHROPIC_VERSION,
            "content-type": "application/json",
        }

    def _messages_to_anthropic(self, messages: List[Message]) -> tuple[str, list]:
        """Split system message from user/assistant messages."""
        system = ""
        msgs = []
        for m in messages:
            if m.role == "system":
                system = m.content
            else:
                msgs.append({"role": m.role, "content": m.content})
        if not msgs:
            msgs = [{"role": "user", "content": "Hello"}]
        return system, msgs

    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse:
        headers = self._build_headers()
        system, msgs = self._messages_to_anthropic(messages)
        payload: dict = {
            "model": self._model_name,
            "max_tokens": kwargs.get("max_tokens", _MAX_TOKENS_DEFAULT),
            "messages": msgs,
        }
        if system:
            payload["system"] = system

        response = await self._client.post(_ANTHROPIC_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

        content_text = ""
        for block in data.get("content", []):
            if block.get("type") == "text":
                content_text += block.get("text", "")

        usage = data.get("usage", {})
        return LLMResponse(
            content=content_text,
            model=data.get("model", self._model_name),
            usage={
                "input_tokens": usage.get("input_tokens", 0),
                "output_tokens": usage.get("output_tokens", 0),
            },
            finish_reason=data.get("stop_reason", "end_turn"),
        )

    async def generate_structured(self, messages: List[Message], response_schema: dict) -> dict:
        """
        Request structured JSON output by instructing the model to respond
        in JSON matching the schema. Parses the first JSON object in the response.
        """
        schema_instruction = (
            f"\n\nRespond ONLY with valid JSON matching this schema:\n{json.dumps(response_schema, indent=2)}"
        )
        augmented = list(messages)
        if augmented and augmented[-1].role == "user":
            augmented[-1] = Message(role="user", content=augmented[-1].content + schema_instruction)
        else:
            augmented.append(Message(role="user", content=schema_instruction))

        response = await self.generate(augmented)
        # Extract JSON from response
        text = response.content.strip()
        # Handle markdown code fences
        if text.startswith("```"):
            lines = text.splitlines()
            text = "\n".join(lines[1:-1]) if len(lines) > 2 else text
        return json.loads(text)

    async def stream(self, messages: List[Message], **kwargs) -> AsyncIterator[str]:
        headers = self._build_headers()
        system, msgs = self._messages_to_anthropic(messages)
        payload = {
            "model": self._model_name,
            "max_tokens": kwargs.get("max_tokens", _MAX_TOKENS_DEFAULT),
            "messages": msgs,
            "stream": True,
        }
        if system:
            payload["system"] = system

        async with self._client.stream("POST", _ANTHROPIC_API_URL, headers=headers, json=payload) as response:
            response.raise_for_status()
            async for line in response.aiter_lines():
                if not line.startswith("data: "):
                    continue
                raw = line[6:]
                if raw == "[DONE]":
                    break
                try:
                    event = json.loads(raw)
                    if event.get("type") == "content_block_delta":
                        delta = event.get("delta", {})
                        if delta.get("type") == "text_delta":
                            yield delta.get("text", "")
                except json.JSONDecodeError:
                    continue
