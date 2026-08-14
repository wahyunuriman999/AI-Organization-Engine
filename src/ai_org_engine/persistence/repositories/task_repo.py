# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Task repository implementation.
"""
import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import TaskRepository
from ai_org_engine.persistence.models import Task, TaskStatus

class SQLAlchemyTaskRepository(TaskRepository):
    """SQLAlchemy implementation of TaskRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def create(self, task_data: Dict[str, Any]) -> Task:
        if 'status' in task_data and isinstance(task_data['status'], str):
            task_data['status'] = TaskStatus[task_data['status']]
            
        task = Task(**task_data)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task
        
    def get_by_id(self, task_id: uuid.UUID) -> Optional[Task]:
        return self.session.get(Task, task_id)
        
    def update_status(self, task_id: uuid.UUID, status: str) -> Optional[Task]:
        task = self.get_by_id(task_id)
        if task:
            task.status = TaskStatus[status]
            self.session.commit()
            self.session.refresh(task)
        return task
        
    def get_by_project(self, project_id: uuid.UUID) -> List[Task]:
        return self.session.execute(
            select(Task).where(Task.project_id == project_id)
        ).scalars().all()
        
    def get_by_assignee(self, role_id: uuid.UUID) -> List[Task]:
        return self.session.execute(
            select(Task).where(Task.assigned_to == role_id)
        ).scalars().all()
