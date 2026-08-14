# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from ai_org_engine.persistence.models import Base
from ai_org_engine.roles.role_registry import RoleRegistry
from ai_org_engine.roles.catalogue import get_all_roles
from ai_org_engine.skills.skill_registry import SkillRegistry
from ai_org_engine.skills.catalogue import get_all_skills
from ai_org_engine.events.bus import EventBus
from ai_org_engine.intelligence.providers.mock_provider import MockProvider
from ai_org_engine.intelligence.model_router import ModelRouter

@pytest.fixture
def db_engine():
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()

@pytest.fixture
def db_session(db_engine):
    Session = sessionmaker(bind=db_engine)
    session = Session()
    yield session
    session.rollback()
    session.close()

@pytest.fixture
def role_registry():
    registry = RoleRegistry()
    for role in get_all_roles():
        registry.register(role)
    return registry

@pytest.fixture
def skill_registry():
    registry = SkillRegistry()
    for skill in get_all_skills():
        registry.register(skill)
    return registry

@pytest.fixture
def event_bus():
    return EventBus()

@pytest.fixture
def mock_provider():
    return MockProvider()

@pytest.fixture
def model_router(mock_provider):
    router = ModelRouter()
    router.register_provider('mock', mock_provider)
    return router
