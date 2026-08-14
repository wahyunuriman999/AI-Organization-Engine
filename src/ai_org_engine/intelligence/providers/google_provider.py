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

class GoogleProvider(LLMProvider):
    def __init__(self, model_name: str = 'gemini-2.5-pro') -> None:
        self._model_name = model_name
        self._api_key = os.getenv('GOOGLE_API_KEY', 'dummy')
        self._client = httpx.AsyncClient(timeout=60.0)
        
    @property
    def model_name(self) -> str:
        return self._model_name
        
    @property
    def capabilities(self) -> List[str]:
        return ['reasoning', 'coding', 'fast']
        
    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse:
        return LLMResponse(content='Google mock', model=self.model_name, usage={}, finish_reason='stop')
        
    async def generate_structured(self, messages: List[Message], response_schema: dict) -> dict:
        raise NotImplementedError()
        
    async def stream(self, messages: List[Message], **kwargs) -> AsyncIterator[str]:
        yield 'Streaming not implemented'
