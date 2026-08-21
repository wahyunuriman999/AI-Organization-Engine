# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest
import os
from unittest.mock import patch, MagicMock
from ai_org_engine.intelligence.providers.anthropic_provider import AnthropicProvider
from ai_org_engine.intelligence.providers.openai_provider import OpenAIProvider
from ai_org_engine.intelligence.provider import Message

# Helper mock classes for httpx
class MockResponse:
    def __init__(self, json_data, status_code=200):
        self._json_data = json_data
        self.status_code = status_code
        self.text = "mocked response"

    def json(self):
        return self._json_data
        
    def raise_for_status(self):
        if self.status_code >= 400:
            raise Exception("HTTP Error")

class MockAsyncClient:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass

    async def post(self, url, **kwargs):
        # We simulate Anthropic and OpenAI responses here
        if "anthropic.com" in url:
            return MockResponse({
                "content": [{"type": "text", "text": '{"result": "mock_anthropic"}'}],
                "id": "msg_123"
            })
        if "openai.com" in url:
            return MockResponse({
                "choices": [{"message": {"content": '{"result": "mock_openai"}'}}],
                "id": "chat_123"
            })
        return MockResponse({})

@pytest.fixture
def mock_httpx(monkeypatch):
    monkeypatch.setattr("httpx.AsyncClient", MockAsyncClient)

@pytest.mark.asyncio
async def test_anthropic_generate_structured(mock_httpx, monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test_key")
    provider = AnthropicProvider(model_name="claude-3-haiku-20240307")
    result = await provider.generate_structured(
        messages=[Message(role="user", content="Test")],
        response_schema={"type": "object", "properties": {"result": {"type": "string"}}}
    )
    assert result == {"result": "mock_anthropic"}

@pytest.mark.asyncio
async def test_openai_generate_structured(mock_httpx, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test_key")
    provider = OpenAIProvider(model_name="gpt-4o-mini")
    result = await provider.generate_structured(
        messages=[Message(role="user", content="Test")],
        response_schema={"type": "object", "properties": {"result": {"type": "string"}}}
    )
    assert result == {"result": "mock_openai"}

def test_provider_initialization_no_key(monkeypatch):
    # Temporarily remove keys
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    
    provider1 = AnthropicProvider()
    assert provider1._api_key == ""
    
    provider2 = OpenAIProvider()
    assert provider2._api_key == ""
