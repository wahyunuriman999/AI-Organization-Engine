# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

import uuid
import pytest
from sqlalchemy.orm import Session
from ai_org_engine.persistence.database import get_engine, get_session_factory, init_db
from ai_org_engine.persistence.models import RoleLifecycleStatus, ProjectStatus
from ai_org_engine.persistence.repositories.role_repo import SQLAlchemyRoleRepository
from ai_org_engine.persistence.repositories.project_repo import SQLAlchemyProjectRepository

@pytest.fixture(scope="module")
def engine():
    eng = get_engine("sqlite:///:memory:")
    init_db(eng)
    yield eng
    eng.dispose()

@pytest.fixture
def session(engine):
    factory = get_session_factory(engine)
    sess = factory()
    yield sess
    sess.rollback()
    sess.close()

def test_role_repository_crud(session: Session):
    repo = SQLAlchemyRoleRepository(session)
    
    # Create
    role_data = {
        "title": "Data Scientist",
        "department": "Engineering",
        "level": "SENIOR",
        "capabilities": {"analysis": 5},
        "skills": {"python": 5},
        "domain_authority": {"data": True},
        "hierarchical_level": 4,
        "personality_traits": {"analytical": 0.9},
        "system_prompt_template": "You are a data scientist.",
        "lifecycle_status": "DRAFT",
        "is_generated": False
    }
    
    role = repo.create(role_data)
    assert role.id is not None
    assert role.title == "Data Scientist"
    assert role.lifecycle_status == RoleLifecycleStatus.DRAFT
    
    # Get
    retrieved = repo.get_by_id(role.id)
    assert retrieved is not None
    assert retrieved.title == "Data Scientist"
    
    # Update lifecycle
    repo.update_lifecycle_status(role.id, "APPROVED")
    retrieved = repo.get_by_id(role.id)
    assert retrieved.lifecycle_status == RoleLifecycleStatus.APPROVED
    
    # Search
    results = repo.search("Data")
    assert len(results) == 1
    assert results[0].title == "Data Scientist"
    
    # Delete
    deleted = repo.delete(role.id)
    assert deleted is True
    assert repo.get_by_id(role.id) is None

def test_project_repository_crud(session: Session):
    repo = SQLAlchemyProjectRepository(session)
    
    # Create
    project_data = {
        "name": "Project Alpha",
        "objective": "Build alpha",
        "status": "INTAKE",
        "complexity": "HIGH",
        "risk_level": "LOW"
    }
    
    project = repo.create(project_data)
    assert project.id is not None
    assert project.name == "Project Alpha"
    assert project.status == ProjectStatus.INTAKE
    
    # Get
    retrieved = repo.get_by_id(project.id)
    assert retrieved.name == "Project Alpha"
    
    # Update status
    repo.update_status(project.id, "EXECUTING")
    retrieved = repo.get_by_id(project.id)
    assert retrieved.status == ProjectStatus.EXECUTING
    
    # List active
    active = repo.get_active()
    assert len(active) > 0
    assert any(p.id == project.id for p in active)
    
    repo.update_status(project.id, "COMPLETED")
    active = repo.get_active()
    assert not any(p.id == project.id for p in active)
