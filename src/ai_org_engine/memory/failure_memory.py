# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Failure Memory for storing root causes and prevention strategies."""

from typing import List, Any
from dataclasses import dataclass
import uuid

@dataclass
class FailureWarning:
    capability: str
    warning: str

class FailureMemory:
    """Stores: what went wrong, root cause, how to prevent."""
    
    def __init__(self, repository: Any):
        self.repository = repository
        
    async def record_failure(self, project_id: str, what_failed: str, root_cause: str, prevention: str) -> None:
        await self.repository.save({
            "id": str(uuid.uuid4()),
            "project_id": project_id,
            "what_failed": what_failed,
            "root_cause": root_cause,
            "prevention": prevention
        })
        
    async def get_warnings_for(self, capability_set: List[str]) -> List[FailureWarning]:
        return []
        
    async def get_common_failures(self) -> List[Any]:
        return await self.repository.get_all_failures()
