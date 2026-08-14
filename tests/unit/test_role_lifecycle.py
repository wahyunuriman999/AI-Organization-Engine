# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest
from ai_org_engine.roles.role_registry import RoleState
from ai_org_engine.roles.catalogue import get_all_roles

def test_role_lifecycle_transitions(role_registry):
    role = role_registry.list_all()[0]
    assert role.state == RoleState.ACTIVE
    
    # Normally we would test transition logic if roles were instantiated in PROPOSED
    role.state = RoleState.PROPOSED
    role.transition_to(RoleState.DRAFT)
    assert role.state == RoleState.DRAFT
    
    role.transition_to(RoleState.VALIDATED)
    assert role.state == RoleState.VALIDATED
    
    role.transition_to(RoleState.APPROVED)
    assert role.state == RoleState.APPROVED
    
    role.transition_to(RoleState.ACTIVE)
    assert role.state == RoleState.ACTIVE
    
    role.transition_to(RoleState.INACTIVE)
    assert role.state == RoleState.INACTIVE
    
    role.transition_to(RoleState.DEPRECATED)
    assert role.state == RoleState.DEPRECATED
    
    role.transition_to(RoleState.ARCHIVED)
    assert role.state == RoleState.ARCHIVED

def test_invalid_transition(role_registry):
    role = role_registry.list_all()[0]
    role.state = RoleState.PROPOSED
    with pytest.raises(Exception):
        role.transition_to(RoleState.ACTIVE)
