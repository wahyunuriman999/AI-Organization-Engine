# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Project Memory for storing project execution data."""

from typing import List, Any
import uuid

class ProjectMemory:
    """Stores: project scope, stack choices, timeline, team size, outcome."""
    
    def __init__(self, repository: Any):
        self.repository = repository
        
    async def record(self, project: Any, outcomes: Any) -> None:
        entry = {
            "id": str(uuid.uuid4()),
            "project_id": project.id,
            "objective": project.objective,
            "outcomes": str(outcomes)
        }
        await self.repository.save(entry)
        
    async def get_by_project(self, project_id: str) -> List[Any]:
        return await self.repository.find_by_project(project_id)
        
    async def get_similar_projects(self, objective: str) -> List[Any]:
        return await self.repository.search(objective)
