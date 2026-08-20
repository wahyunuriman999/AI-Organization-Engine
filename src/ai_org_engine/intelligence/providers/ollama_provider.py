# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
Ollama provider — calls a local Ollama server via its REST API.
Default base URL: http://localhost:11434
Set OLLAMA_BASE_URL to override.
"""
import json
import logging
import os
from typing import List, AsyncIterator
from ..provider import LLMProvider, Message, LLMResponse

logger = logging.getLogger(__name__)


class OllamaProvider(LLMProvider):
    """
    Real Ollama local inference integration via /api/chat endpoint.
    No API key required — runs entirely locally.

    Environment variables:
        OLLAMA_BASE_URL  — optional override (default: http://localhost:11434)
        OLLAMA_MODEL     — optional override (default: llama3)
    """

    def __init__(self, model_name: str | None = None, base_url: str | None = None) -> None:
        import httpx
        self._model_name = model_name or os.getenv("OLLAMA_MODEL", "llama3")
        self._base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")).rstrip("/")
        self._client = httpx.AsyncClient(timeout=300.0)  # local models can be slow

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def capabilities(self) -> List[str]:
        return ["fast", "local", "offline"]

    def _messages_to_ollama(self, messages: List[Message]) -> list:
        return [{"role": m.role, "content": m.content} for m in messages]

    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse:
        url = f"{self._base_url}/api/chat"
        payload = {
            "model": self._model_name,
            "messages": self._messages_to_ollama(messages),
            "stream": False,
            "options": {
                "num_predict": kwargs.get("max_tokens", 2048),
                "temperature": kwargs.get("temperature", 0.7),
            },
        }

        response = await self._client.post(url, json=payload)
        response.raise_for_status()
        data = response.json()

        content = data.get("message", {}).get("content", "")
        usage = {
            "input_tokens": data.get("prompt_eval_count", 0),
            "output_tokens": data.get("eval_count", 0),
        }
        return LLMResponse(
            content=content,
            model=self._model_name,
            usage=usage,
            finish_reason=data.get("done_reason", "stop"),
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
        url = f"{self._base_url}/api/chat"
        payload = {
            "model": self._model_name,
            "messages": self._messages_to_ollama(messages),
            "stream": True,
        }

        async with self._client.stream("POST", url, json=payload) as response:
            response.raise_for_status()
            async for line in response.aiter_lines():
                if not line:
                    continue
                try:
                    event = json.loads(line)
                    content = event.get("message", {}).get("content", "")
                    if content:
                        yield content
                    if event.get("done"):
                        break
                except json.JSONDecodeError:
                    continue
