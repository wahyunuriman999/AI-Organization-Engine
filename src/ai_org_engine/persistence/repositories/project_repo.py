# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Project repository implementation.
"""
import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import ProjectRepository
from ai_org_engine.persistence.models import Project, ProjectStatus, ProjectComplexity, ProjectRiskLevel

class SQLAlchemyProjectRepository(ProjectRepository):
    """SQLAlchemy implementation of ProjectRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def create(self, project_data: Dict[str, Any]) -> Project:
        if 'status' in project_data and isinstance(project_data['status'], str):
            project_data['status'] = ProjectStatus[project_data['status']]
        if 'complexity' in project_data and isinstance(project_data['complexity'], str):
            project_data['complexity'] = ProjectComplexity[project_data['complexity']]
        if 'risk_level' in project_data and isinstance(project_data['risk_level'], str):
            project_data['risk_level'] = ProjectRiskLevel[project_data['risk_level']]
            
        project = Project(**project_data)
        self.session.add(project)
        self.session.commit()
        self.session.refresh(project)
        return project
        
    def get_by_id(self, project_id: uuid.UUID) -> Optional[Project]:
        return self.session.get(Project, project_id)
        
    def update_status(self, project_id: uuid.UUID, status: str) -> Optional[Project]:
        project = self.get_by_id(project_id)
        if project:
            project.status = ProjectStatus[status]
            self.session.commit()
            self.session.refresh(project)
        return project
        
    def get_active(self) -> List[Project]:
        inactive_statuses = [ProjectStatus.COMPLETED, ProjectStatus.FAILED]
        return self.session.execute(
            select(Project).where(Project.status.not_in(inactive_statuses))
        ).scalars().all()
        
    def list_all(self) -> List[Project]:
        return self.session.execute(select(Project)).scalars().all()
