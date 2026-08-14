# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
def test_all_skills_loaded(skill_registry):
    skills = skill_registry.list_all()
    assert len(skills) >= 100, f'Expected 100+ skills, got {len(skills)}'

def test_find_by_category(skill_registry):
    eng = skill_registry.find_by_category('engineering')
    assert len(eng) >= 20

def test_find_by_capability(skill_registry):
    results = skill_registry.find_by_capability('api_development')
    assert len(results) > 0

def test_search_skills(skill_registry):
    results = skill_registry.search('python')
    assert len(results) > 0

def test_skill_has_capabilities(skill_registry):
    for skill in skill_registry.list_all():
        assert len(skill.capabilities_provided) > 0, f'Skill {skill.id} missing capabilities'
