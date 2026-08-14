# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import asyncio
from typing import List, AsyncIterator, Dict
from ..provider import LLMProvider, Message, LLMResponse

class MockProvider(LLMProvider):
    def __init__(self, model_name: str = 'mock-model') -> None:
        self._model_name = model_name
        
    @property
    def model_name(self) -> str:
        return self._model_name
        
    @property
    def capabilities(self) -> List[str]:
        return ['reasoning', 'coding', 'fast', 'vision']
        
    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse:
        await asyncio.sleep(0.1)
        return LLMResponse(content='Mock response', model=self.model_name, usage={'total_tokens': 42}, finish_reason='stop')
        
    async def generate_structured(self, messages: List[Message], response_schema: dict) -> dict:
        return {'result': 'mock structured'}
        
    async def stream(self, messages: List[Message], **kwargs) -> AsyncIterator[str]:
        yield 'Mock '
        yield 'response '
        yield 'stream'
