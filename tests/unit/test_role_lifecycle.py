# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Tests for role lifecycle status management (P1 scope).
Note: RoleInstance lifecycle (transition_to, state machines) is a P2 concept.
P1 tests validate that RoleDefinition.lifecycle_status is correctly set.
"""
import pytest
from ai_org_engine.roles.base_role import RoleLifecycleStatus
from ai_org_engine.roles.catalogue import get_all_roles


def test_catalogue_roles_are_deployed(role_registry):
    """All pre-built catalogue roles must be APPROVED or ACTIVE (deployed status)."""
    deployed = {RoleLifecycleStatus.ACTIVE, RoleLifecycleStatus.APPROVED}
    for role in role_registry.list_all():
        assert role.lifecycle_status in deployed, (
            f"Catalogue role {role.id} should be APPROVED or ACTIVE but is {role.lifecycle_status}"
        )


def test_composed_role_is_proposed(role_composer):
    """Composed roles start as PROPOSED, never auto-approved."""
    result = role_composer.compose_from_skills(
        ['skill.engineering.python.core', 'skill.engineering.data.sql']
    )
    assert result.role.lifecycle_status == RoleLifecycleStatus.PROPOSED, (
        f"Composed role must be PROPOSED, got {result.role.lifecycle_status}"
    )


def test_gap_role_is_proposed(role_composer):
    """Gap-filler roles are PROPOSED and must be validated before use."""
    result = role_composer.generate_role_from_gap(['containerization'])
    assert result.role.lifecycle_status == RoleLifecycleStatus.PROPOSED


def test_lifecycle_status_enum_values():
    """Verify all expected lifecycle statuses are defined."""
    expected = ['PROPOSED', 'ACTIVE', 'INACTIVE', 'DEPRECATED', 'ARCHIVED']
    actual = [s.value for s in RoleLifecycleStatus]
    for e in expected:
        assert e in actual, f"Missing lifecycle status: {e}"


def test_registry_filter_by_status(role_registry, all_roles):
    """Registry can filter roles by lifecycle status."""
    approved_roles = role_registry.list_all(status_filter=RoleLifecycleStatus.APPROVED)
    active_roles = role_registry.list_all(status_filter=RoleLifecycleStatus.ACTIVE)
    total_deployed = len(approved_roles) + len(active_roles)
    assert total_deployed > 0, "Must have at least some APPROVED or ACTIVE roles"
    assert total_deployed <= len(all_roles)
