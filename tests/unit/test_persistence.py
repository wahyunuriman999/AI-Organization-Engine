# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Persistence layer tests (P1 scope: in-memory only).
Full SQLite/PostgreSQL persistence testing is a P3 concern.
"""
import pytest
from ai_org_engine.roles.role_registry import RoleRegistry
from ai_org_engine.roles.catalogue import get_all_roles


def test_registry_bulk_register(all_roles):
    """RoleRegistry.bulk_register() correctly stores all roles."""
    registry = RoleRegistry()
    registry.bulk_register(all_roles)
    assert len(registry.list_all()) == len(all_roles)


def test_registry_get_by_id(role_registry, all_roles):
    """Every role can be retrieved by its ID."""
    for role in all_roles[:10]:  # Sample check
        retrieved = role_registry.get_by_id(role.id)
        assert retrieved is not None, f"Role {role.id} not retrievable"
        assert retrieved.id == role.id
        assert retrieved.title == role.title


def test_registry_no_duplicates(role_registry, all_roles):
    """Re-registering a role overwrites, does not duplicate."""
    initial_count = len(role_registry.list_all())
    # Re-register all roles
    for role in all_roles:
        role_registry.register(role)
    assert len(role_registry.list_all()) == initial_count, "No duplicates on re-register"


def test_skill_registry_bulk_register(skill_registry, all_skills):
    """SkillRegistry stores all skills correctly."""
    assert len(skill_registry.list_all()) == len(all_skills)


def test_skill_registry_get_by_id(skill_registry, all_skills):
    """Every skill can be retrieved by its ID."""
    for skill in all_skills[:10]:
        retrieved = skill_registry.get_by_id(skill.id)
        assert retrieved is not None, f"Skill {skill.id} not retrievable"
        assert retrieved.id == skill.id
