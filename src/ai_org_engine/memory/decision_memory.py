# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Decision Memory for storing past decisions."""

from typing import List, Any
from dataclasses import dataclass
import uuid

@dataclass
class DecisionPrecedent:
    id: str
    decision: str
    rationale: str
    alternatives: str
    outcome: str

class DecisionMemory:
    """Stores: decision text, rationale, who decided, confidence, actual outcome, was it revisited."""
    
    def __init__(self, repository: Any):
        self.repository = repository
        
    async def record(self, decision: str, rationale: str, alternatives: str, outcome: str) -> None:
        entry = DecisionPrecedent(
            id=str(uuid.uuid4()),
            decision=decision,
            rationale=rationale,
            alternatives=alternatives,
            outcome=outcome
        )
        await self.repository.save(entry)
        
    async def find_precedent(self, topic: str) -> List[DecisionPrecedent]:
        return await self.repository.search(topic)
        
    async def get_by_domain(self, domain: str) -> List[Any]:
        return await self.repository.find_by_domain(domain)
