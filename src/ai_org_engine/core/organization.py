# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""OrganizationEngine - The main entry point for the AI Organization Engine."""

import asyncio
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from enum import Enum
import uuid

from ..persistence.events import EventBus, Event, EventType
from ..models import Project, ProjectStatus
from ..roles import RoleDefinition
from ..skills import SkillRegistry
from .capability_engine import CapabilityEngine
from .workforce_optimizer import WorkforceOptimizer
from .team_builder import TeamBuilder
from .task_engine import TaskEngine
from .execution import ExecutionEngine
from ..discussion.session import DiscussionEngine
from ..memory.manager import MemoryManager


@dataclass
class ProjectResult:
    """End-to-end project execution result."""
    project_id: str
    deliverables: List[Dict[str, Any]]
    status: str
    metadata: Dict[str, Any] = field(default_factory=dict)


class OrganizationEngine:
    """The main organization execution engine."""
    
    def __init__(self, capability_engine: CapabilityEngine, role_registry: Any, 
                 skill_registry: Any, team_builder: TeamBuilder, 
                 discussion_engine: DiscussionEngine, task_engine: TaskEngine, 
                 execution_engine: ExecutionEngine, workforce_optimizer: WorkforceOptimizer, 
                 governance: Any, memory_manager: MemoryManager, 
                 event_bus: EventBus, llm_router: Any):
        """Initialize the OrganizationEngine."""
        self.capability_engine = capability_engine
        self.role_registry = role_registry
        self.skill_registry = skill_registry
        self.team_builder = team_builder
        self.discussion_engine = discussion_engine
        self.task_engine = task_engine
        self.execution_engine = execution_engine
        self.workforce_optimizer = workforce_optimizer
        self.governance = governance
        self.memory_manager = memory_manager
        self.event_bus = event_bus
        self.llm_router = llm_router

    async def run_project(self, objective: str) -> ProjectResult:
        """Full end-to-end project execution."""
        # 1. Parse objective
        project = await self._intake(objective)
        await self.event_bus.publish(Event("project_intake_completed", project.id))
        
        # 2. Analyze capabilities needed
        capabilities = await self.capability_engine.analyze(project)
        await self.event_bus.publish(Event("project_analyzed", project.id, data={"capabilities": capabilities}))
        
        # 3. Discover roles
        candidate_roles = await self._discover_roles(capabilities.capabilities)
        
        # 4. Optimize workforce (synchronous deterministic)
        cap_names = [c.name for c in capabilities.capabilities]
        project_context = {
            'risk_level': capabilities.risk_level,
            'complexity': capabilities.complexity,
        }
        team_spec = self.workforce_optimizer.optimize(cap_names, candidate_roles, project_context)
        await self.event_bus.publish(Event(
            event_type=EventType.TEAM_FORMED,
            source='organization_engine',
            project_id=project.id
        ))
        
        # 5. Build team
        team = await self.team_builder.assemble(team_spec)
        
        # 6. Conduct discussion
        decisions = await self.discussion_engine.run_discussion(team, project)
        await self.event_bus.publish(Event("project_discussed", project.id, data={"decisions": decisions}))
        
        # 7. Decompose tasks
        tasks = await self.task_engine.decompose(project, decisions, team)
        await self.event_bus.publish(Event("project_planned", project.id, data={"tasks": tasks}))
        
        # 8. Execute
        results = await self.execution_engine.execute(tasks, team)
        await self.event_bus.publish(Event("project_executed", project.id))
        
        # 9. Review & deliver
        deliverables = await self._review_and_deliver(results, team, project)
        
        # 10. Record to memory
        await self.memory_manager.record_project(project, decisions, results)
        
        return deliverables

    async def _intake(self, objective: str) -> Project:
        """Parse objective, create project, set initial status."""
        project = Project(
            id=str(uuid.uuid4()),
            objective=objective,
            status=ProjectStatus.INTAKE
        )
        return project

    async def _discover_roles(self, capabilities: List[Any]) -> List[RoleDefinition]:
        """Find roles that match required capabilities."""
        # Implementation assumes role_registry can query by capabilities
        roles = []
        for cap in capabilities:
            matched = await self.role_registry.find_by_capability(cap.name)
            roles.extend(matched)
        # Deduplicate
        unique_roles = {r.id: r for r in roles}
        return list(unique_roles.values())
        
    async def _review_and_deliver(self, results: List[Any], team: Any, project: Project) -> ProjectResult:
        """Review deliverables and complete project."""
        project.status = ProjectStatus.REVIEWING
        await self.event_bus.publish(Event("project_reviewing", project.id))
        
        # Stub for review logic using ReviewEngine later
        project.status = ProjectStatus.COMPLETED
        await self.event_bus.publish(Event("project_completed", project.id))
        
        return ProjectResult(
            project_id=project.id,
            deliverables=[r.output for r in results],
            status=project.status.value
        )
