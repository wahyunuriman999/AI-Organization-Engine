# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
def test_all_roles_loaded(role_registry):
    roles = role_registry.list_all()
    assert len(roles) >= 72, f'Expected 72+ roles, got {len(roles)}'

def test_find_by_capability(role_registry):
    results = role_registry.find_by_capability('strategic_planning')
    assert len(results) > 0
    assert any(r.title == 'Chief Executive Officer' or 'CEO' in r.title for r in results)

def test_find_by_department(role_registry):
    eng = role_registry.find_by_department('engineering')
    assert len(eng) >= 10

def test_search_roles(role_registry):
    results = role_registry.search('backend')
    assert len(results) > 0

def test_every_role_has_system_prompt(role_registry):
    for role in role_registry.list_all():
        assert role.system_prompt_template, f'Role {role.id} missing system prompt'
        assert len(role.system_prompt_template) > 20

def test_every_role_has_capabilities(role_registry):
    for role in role_registry.list_all():
        assert len(role.capabilities) > 0, f'Role {role.id} has no capabilities'

def test_hierarchy_levels(role_registry):
    ceo = role_registry.get_by_id('exec.ceo')
    if ceo:
        assert ceo.hierarchical_level == 1
