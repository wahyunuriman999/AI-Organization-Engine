# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import httpx
import os
import json
from typing import List, AsyncIterator, Dict
from ..provider import LLMProvider, Message, LLMResponse

class OpenAIProvider(LLMProvider):
    def __init__(self, model_name: str = 'gpt-4o') -> None:
        self._model_name = model_name
        self._api_key = os.getenv('OPENAI_API_KEY', 'dummy')
        self._client = httpx.AsyncClient(timeout=60.0)
        
    @property
    def model_name(self) -> str:
        return self._model_name
        
    @property
    def capabilities(self) -> List[str]:
        return ['reasoning', 'coding', 'vision']
        
    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse:
        url = 'https://api.openai.com/v1/chat/completions'
        headers = {'Authorization': f'Bearer {self._api_key}', 'Content-Type': 'application/json'}
        data = {'model': self.model_name, 'messages': [{'role': m.role, 'content': m.content} for m in messages], **kwargs}
        response = await self._client.post(url, headers=headers, json=data)
        response.raise_for_status()
        resp_data = response.json()
        return LLMResponse(
            content=resp_data['choices'][0]['message']['content'],
            model=self.model_name,
            usage=resp_data.get('usage', {}),
            finish_reason=resp_data['choices'][0]['finish_reason']
        )
        
    async def generate_structured(self, messages: List[Message], response_schema: dict) -> dict:
        raise NotImplementedError()
        
    async def stream(self, messages: List[Message], **kwargs) -> AsyncIterator[str]:
        yield 'Streaming not implemented'
