# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""P1.1 Validation Script"""
import sys
sys.path.insert(0, 'src')

from ai_org_engine.roles.catalogue import get_all_roles
from ai_org_engine.skills.catalogue import get_all_skills

roles = get_all_roles()
skills = get_all_skills()

print("=== P1.1 VALIDATION ===")
print(f"Total Roles: {len(roles)}")
print(f"Total Skills: {len(skills)}")
print()

depts = {}
for r in roles:
    d = r.department
    depts[d] = depts.get(d, 0) + 1
for d, c in sorted(depts.items()):
    print(f"  [{d}] {c} roles")

print()

domains = {}
for s in skills:
    d = s.domain
    domains[d] = domains.get(d, 0) + 1
for d, c in sorted(domains.items()):
    print(f"  [{d}] {c} skills")

print()

no_prompt = [r.id for r in roles if not r.system_prompt_template or len(r.system_prompt_template) < 50]
print(f"Roles without real prompt (<50 chars): {len(no_prompt)}")
for rid in no_prompt[:5]:
    print(f"  - {rid}")

no_caps = [r.id for r in roles if not r.capabilities or len(r.capabilities) < 2]
print(f"Roles with <2 capabilities: {len(no_caps)}")

no_skill_caps = [s.id for s in skills if not s.capabilities_provided]
print(f"Skills with no capabilities: {len(no_skill_caps)}")

print()
role_pass = len(roles) >= 72
skill_pass = len(skills) >= 114
status = "PASS" if role_pass and skill_pass else "FAIL"
print(f"ROLE GATE (>=72): {'PASS' if role_pass else 'FAIL'} ({len(roles)})")
print(f"SKILL GATE (>=114): {'PASS' if skill_pass else 'FAIL'} ({len(skills)})")
print(f"P1.1 STATUS: {status}")

if not role_pass or not skill_pass:
    sys.exit(1)
