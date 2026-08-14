# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Task Engine for task decomposition and assignment."""

from typing import List, Any
from dataclasses import dataclass
import uuid

@dataclass
class Task:
    id: str
    project_id: str
    description: str
    assigned_role_id: str
    status: str
    dependencies: List[str]

@dataclass
class TaskAssignment:
    task: Task
    role_id: str

class TaskEngine:
    """Decomposes projects into actionable tasks."""
    
    def __init__(self, llm_router: Any):
        self.llm_router = llm_router
        self.tasks = {}
        
    async def decompose(self, project: Any, decisions: Any, team: Any) -> List[Task]:
        """Uses LLM to break project into tasks."""
        # Simulated LLM processing
        tasks = [
            Task(
                id=str(uuid.uuid4()),
                project_id=project.id,
                description=f"Initial task for {project.objective}",
                assigned_role_id=team.members[0].role.id if team.members else "",
                status="PENDING",
                dependencies=[]
            )
        ]
        for task in tasks:
            self.tasks[task.id] = task
        return tasks
        
    def assign_task(self, task: Task, role: Any) -> TaskAssignment:
        task.assigned_role_id = role.id
        return TaskAssignment(task=task, role_id=role.id)
        
    def update_status(self, task_id: str, status: str) -> None:
        if task_id in self.tasks:
            self.tasks[task_id].status = status
            
    def get_blocked_tasks(self, project_id: str) -> List[Task]:
        return [t for t in self.tasks.values() if t.project_id == project_id and t.status == "BLOCKED"]
        
    def get_dependency_graph(self, project_id: str) -> dict:
        """Returns task DAG."""
        graph = {}
        for t in self.tasks.values():
            if t.project_id == project_id:
                graph[t.id] = t.dependencies
        return graph
