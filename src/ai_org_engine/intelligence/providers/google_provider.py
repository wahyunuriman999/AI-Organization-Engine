# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
Google Gemini provider — calls the real Gemini API via httpx.
Set GOOGLE_API_KEY env var. Uses generateContent endpoint.
"""
import os
import json
import logging
from typing import List, AsyncIterator
from ..provider import LLMProvider, Message, LLMResponse

logger = logging.getLogger(__name__)

_GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
_MAX_TOKENS_DEFAULT = 4096


class GoogleProvider(LLMProvider):
    """
    Real Google Gemini API integration via the REST generateContent endpoint.

    Environment variables:
        GOOGLE_API_KEY  — required for live calls
        GOOGLE_MODEL    — optional override (default: gemini-2.5-pro)
    """

    def __init__(self, model_name: str | None = None) -> None:
        import httpx
        self._model_name = model_name or os.getenv("GOOGLE_MODEL", "gemini-2.5-pro")
        self._api_key = os.getenv("GOOGLE_API_KEY", "")
        self._client = httpx.AsyncClient(timeout=120.0)

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def capabilities(self) -> List[str]:
        return ["reasoning", "coding", "fast", "multimodal"]

    def _build_url(self, endpoint: str = "generateContent") -> str:
        if not self._api_key:
            raise RuntimeError(
                "GOOGLE_API_KEY is not set. "
                "Export it or use MockProvider for offline development."
            )
        return f"{_GEMINI_API_BASE}/{self._model_name}:{endpoint}?key={self._api_key}"

    def _messages_to_gemini(self, messages: List[Message]) -> tuple[str, list]:
        """Gemini separates system_instruction from contents."""
        system = ""
        contents = []
        for m in messages:
            if m.role == "system":
                system = m.content
            else:
                # Gemini uses 'user' and 'model' roles
                gemini_role = "model" if m.role == "assistant" else "user"
                contents.append({"role": gemini_role, "parts": [{"text": m.content}]})
        if not contents:
            contents = [{"role": "user", "parts": [{"text": "Hello"}]}]
        return system, contents

    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse:
        url = self._build_url("generateContent")
        system, contents = self._messages_to_gemini(messages)

        payload: dict = {
            "contents": contents,
            "generationConfig": {
                "maxOutputTokens": kwargs.get("max_tokens", _MAX_TOKENS_DEFAULT),
                "temperature": kwargs.get("temperature", 0.7),
            },
        }
        if system:
            payload["system_instruction"] = {"parts": [{"text": system}]}

        response = await self._client.post(url, json=payload)
        response.raise_for_status()
        data = response.json()

        candidates = data.get("candidates", [])
        content_text = ""
        if candidates:
            parts = candidates[0].get("content", {}).get("parts", [])
            content_text = "".join(p.get("text", "") for p in parts)

        usage = data.get("usageMetadata", {})
        return LLMResponse(
            content=content_text,
            model=self._model_name,
            usage={
                "input_tokens": usage.get("promptTokenCount", 0),
                "output_tokens": usage.get("candidatesTokenCount", 0),
            },
            finish_reason=candidates[0].get("finishReason", "STOP") if candidates else "STOP",
        )

    async def generate_structured(self, messages: List[Message], response_schema: dict) -> dict:
        schema_instruction = (
            f"\n\nRespond ONLY with valid JSON matching this schema:\n{json.dumps(response_schema, indent=2)}"
        )
        augmented = list(messages)
        if augmented and augmented[-1].role == "user":
            augmented[-1] = Message(role="user", content=augmented[-1].content + schema_instruction)
        else:
            augmented.append(Message(role="user", content=schema_instruction))

        response = await self.generate(augmented)
        text = response.content.strip()
        if text.startswith("```"):
            lines = text.splitlines()
            text = "\n".join(lines[1:-1]) if len(lines) > 2 else text
        return json.loads(text)

    async def stream(self, messages: List[Message], **kwargs) -> AsyncIterator[str]:
        url = self._build_url("streamGenerateContent")
        system, contents = self._messages_to_gemini(messages)
        payload = {
            "contents": contents,
            "generationConfig": {"maxOutputTokens": kwargs.get("max_tokens", _MAX_TOKENS_DEFAULT)},
        }
        if system:
            payload["system_instruction"] = {"parts": [{"text": system}]}

        async with self._client.stream("POST", url, json=payload) as response:
            response.raise_for_status()
            buffer = ""
            async for chunk in response.aiter_text():
                buffer += chunk
                # Gemini streams newline-delimited JSON objects
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    line = line.strip().lstrip(",").lstrip("[").rstrip("]")
                    if not line:
                        continue
                    try:
                        event = json.loads(line)
                        candidates = event.get("candidates", [])
                        if candidates:
                            parts = candidates[0].get("content", {}).get("parts", [])
                            for p in parts:
                                if p.get("text"):
                                    yield p["text"]
                    except json.JSONDecodeError:
                        continue
