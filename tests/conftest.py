# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import sys
import os
import pytest

# Ensure src/ is on the path for all tests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ai_org_engine.roles.role_registry import RoleRegistry
from ai_org_engine.roles.catalogue import get_all_roles
from ai_org_engine.skills.skill_registry import SkillRegistry
from ai_org_engine.skills.catalogue import get_all_skills
from ai_org_engine.persistence.events import EventBus
from ai_org_engine.governance.authority import AuthorityEngine
from ai_org_engine.core.workforce_optimizer import WorkforceOptimizer
from ai_org_engine.roles.role_composer import RoleComposer


@pytest.fixture
def all_roles():
    return get_all_roles()


@pytest.fixture
def all_skills():
    return get_all_skills()


@pytest.fixture
def role_registry(all_roles):
    registry = RoleRegistry()
    for role in all_roles:
        registry.register(role)
    return registry


@pytest.fixture
def skill_registry(all_skills):
    registry = SkillRegistry()
    for skill in all_skills:
        registry.register(skill)
    return registry


@pytest.fixture
def event_bus():
    return EventBus()


@pytest.fixture
def authority_engine():
    return AuthorityEngine()


@pytest.fixture
def workforce_optimizer():
    return WorkforceOptimizer()


@pytest.fixture
def role_composer(skill_registry, role_registry):
    return RoleComposer(skill_registry=skill_registry, role_registry=role_registry)


@pytest.fixture
def mock_provider():
    """Minimal mock LLM provider that returns deterministic responses."""
    class MockProvider:
        async def generate(self, prompt: str, **kwargs) -> str:
            return f"Mock response for: {prompt[:50]}"
        
        async def generate_structured(self, prompt: str, schema: dict, **kwargs) -> dict:
            return {"mock": True, "prompt": prompt[:50]}
    
    return MockProvider()
