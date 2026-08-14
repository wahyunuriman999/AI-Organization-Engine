# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import List, AsyncIterator, Dict, Any

class ModelTier(Enum):
    HIGH = 'high'
    MEDIUM = 'medium'
    LOW = 'low'

@dataclass
class Message:
    role: str
    content: str

@dataclass
class LLMResponse:
    content: str
    model: str
    usage: Dict[str, int]
    finish_reason: str

class LLMProvider(ABC):
    @abstractmethod
    async def generate(self, messages: List[Message], **kwargs) -> LLMResponse: ...
    
    @abstractmethod
    async def generate_structured(self, messages: List[Message], response_schema: dict) -> dict: ...
    
    @abstractmethod
    async def stream(self, messages: List[Message], **kwargs) -> AsyncIterator[str]: ...
    
    @property
    @abstractmethod
    def model_name(self) -> str: ...
    
    @property
    @abstractmethod
    def capabilities(self) -> List[str]: ...
