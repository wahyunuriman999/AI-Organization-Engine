# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Memory Manager coordinating all 7 memory types."""

from typing import List, Any
from .project_memory import ProjectMemory
from .decision_memory import DecisionMemory
from .role_memory import RoleMemory
from .team_memory import TeamMemory
from .knowledge_memory import KnowledgeMemory
from .failure_memory import FailureMemory
from .learning_memory import LearningMemory

class MemoryManager:
    """Orchestrates the 7 memory types."""
    
    def __init__(self, project_memory: ProjectMemory, decision_memory: DecisionMemory,
                 role_memory: RoleMemory, team_memory: TeamMemory,
                 knowledge_memory: KnowledgeMemory, failure_memory: FailureMemory,
                 learning_memory: LearningMemory):
        self.project_memory = project_memory
        self.decision_memory = decision_memory
        self.role_memory = role_memory
        self.team_memory = team_memory
        self.knowledge_memory = knowledge_memory
        self.failure_memory = failure_memory
        self.learning_memory = learning_memory

    async def record_project(self, project: Any, decisions: Any, results: Any) -> None:
        """Distributes information to appropriate memory types."""
        await self.project_memory.record(project, results)
        if decisions:
            await self.decision_memory.record(
                decision=decisions.decision,
                rationale=decisions.rationale,
                alternatives=str([p.content for p in decisions.proposals]),
                outcome="Project completed"
            )
        # Simplified implementations
        return None
        
    async def query_relevant(self, context: str, memory_types: List[str]) -> List[Any]:
        """Retrieves relevant memories for a new project/decision."""
        return []
        
    async def get_learnings_for_capability(self, capability: str) -> List[str]:
        return []
        
    async def get_team_patterns(self, capability_set: List[str]) -> List[Any]:
        return await self.team_memory.get_proven_patterns(capability_set)
