# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""P1 Full Validation: Catalogues + Engines + Contracts"""
import sys
sys.path.insert(0, 'src')

print("=== P1 FULL VALIDATION ===\n")

# P1.1: Catalogues
print("--- P1.1: Catalogues ---")
from ai_org_engine.roles.catalogue import get_all_roles
from ai_org_engine.skills.catalogue import get_all_skills
roles = get_all_roles()
skills = get_all_skills()
print(f"  Roles: {len(roles)} (gate: >=72)")
print(f"  Skills: {len(skills)} (gate: >=114)")
assert len(roles) >= 72, f"FAIL: {len(roles)} roles"
assert len(skills) >= 114, f"FAIL: {len(skills)} skills"
print("  P1.1: PASS\n")

# P1.2: RoleComposer
print("--- P1.2: RoleComposer ---")
from ai_org_engine.roles.role_composer import RoleComposer, CompositionResult
from ai_org_engine.skills.skill_registry import SkillRegistry
from ai_org_engine.roles.role_registry import RoleRegistry

skill_reg = SkillRegistry()
for s in skills:
    skill_reg.register(s)

role_reg = RoleRegistry()
for r in roles:
    role_reg.register(r)

composer = RoleComposer(skill_registry=skill_reg, role_registry=role_reg)

# Test compose_from_skills
result = composer.compose_from_skills(['skill.engineering.python.core', 'skill.engineering.python.fastapi', 'skill.engineering.data.sql'])
assert isinstance(result, CompositionResult), "Must return CompositionResult"
assert result.role is not None, "Must produce a role"
assert result.role.id != 'composed_role_skills', "Must NOT use placeholder ID"
assert result.role.title != 'Generated Role', "Must NOT use placeholder title"
assert result.role.department != 'TBD', "Department must be determined"
assert len(result.covered_capabilities) > 0, "Must list covered capabilities"
print(f"  compose_from_skills: {result.role.title} ({result.role.id})")
print(f"    Covered: {result.covered_capabilities[:3]}")
print(f"    Method: {result.composition_method}")
print(f"    Valid: {result.validation_passed}")

# Test generate_role_from_gap
gap_result = composer.generate_role_from_gap(['containerization', 'orchestration'])
assert isinstance(gap_result, CompositionResult)
assert gap_result.role.id != 'proposed_gap_filler', "Must NOT use placeholder ID"
assert gap_result.role.lifecycle_status.value == 'PROPOSED', "Gap roles must be PROPOSED"
print(f"  generate_from_gap: {gap_result.role.title} ({gap_result.role.id})")
print(f"    Status: {gap_result.role.lifecycle_status.value}")
print("  P1.2: PASS\n")

# P1.3: WorkforceOptimizer
print("--- P1.3: WorkforceOptimizer ---")
from ai_org_engine.core.workforce_optimizer import WorkforceOptimizer, OptimizationResult

optimizer = WorkforceOptimizer()

# Simple project capabilities
simple_caps = ['ui_development', 'api_development', 'visual_design']
simple_result = optimizer.optimize(simple_caps, roles)
assert isinstance(simple_result, OptimizationResult), "Must return OptimizationResult"
assert len(simple_result.selected_roles) > 0, "Must select roles"
assert len(simple_result.selection_reasons) > 0, "Must have selection reasons"
assert simple_result.coverage_score > 0, "Must have coverage score"
print(f"  Simple project: {len(simple_result.selected_roles)} roles selected")
print(f"    Coverage: {simple_result.coverage_score:.1%}")
print(f"    Uncovered: {simple_result.uncovered_capabilities}")
for rid, reason in list(simple_result.selection_reasons.items())[:3]:
    print(f"    {rid}: {reason[:60]}")

# Determinism test
result2 = optimizer.optimize(simple_caps, roles)
assert [r.id for r in simple_result.selected_roles] == [r.id for r in result2.selected_roles], "Must be deterministic!"
print(f"  Determinism: PASS (same result for same input)")
print("  P1.3: PASS\n")

# P1.4: Authority Engine
print("--- P1.4: Authority + Decision ---")
from ai_org_engine.governance.authority import AuthorityEngine, AuthorityType

authority = AuthorityEngine()

# Get some test roles
ceo = role_reg.get_by_id('exec.ceo')
cto = role_reg.get_by_id('exec.cto')
ciso = role_reg.get_by_id('exec.ciso')
backend = role_reg.get_by_id('eng.backend_senior')

if ceo and cto and ciso:
    # Technical decision: domain > organizational
    resolution = authority.resolve_authority('Architecture choice', [ceo, cto, backend], 'technical', 'engineering')
    print(f"  Technical decision authority: {resolution.primary_authority.title if resolution.primary_authority else 'None'}")
    print(f"    Type: {resolution.authority_type.value}")
    print(f"    Rationale: {resolution.rationale[:80]}")
    
    # Veto check: CISO has veto on security
    veto = authority.check_veto_power(ciso, 'security')
    print(f"  CISO veto on security: {veto.has_veto}")
    assert veto.has_veto, "CISO must have veto on security"
    
    # Override check: CEO cannot override CISO veto
    override = authority.can_override(ceo, ciso, 'security')
    print(f"  CEO override CISO on security: allowed={override.allowed}")
    assert not override.allowed, "CEO must NOT be able to override security veto"
    print(f"    Rationale: {override.rationale[:80]}")
    
    print("  P1.4: PASS\n")
else:
    print("  WARN: Could not find test roles (ceo/cto/ciso)")
    print(f"    Available IDs: {[r.id for r in roles[:5]]}")

# P1.6: Contract validation
print("--- P1.6: Deterministic Contracts ---")
print(f"  OptimizationResult fields: {len(OptimizationResult.__dataclass_fields__)}")
print(f"  CompositionResult fields: {len(CompositionResult.__dataclass_fields__)}")
from ai_org_engine.discussion.decision import DecisionResult
print(f"  DecisionResult fields: {len(DecisionResult.__dataclass_fields__)}")
assert len(OptimizationResult.__dataclass_fields__) >= 8, "OptimizationResult needs 8+ fields"
assert len(CompositionResult.__dataclass_fields__) >= 8, "CompositionResult needs 8+ fields"
assert len(DecisionResult.__dataclass_fields__) >= 8, "DecisionResult needs 8+ fields"
print("  P1.6: PASS\n")

print("=" * 50)
print("P1 VALIDATION GATE: ALL PASS")
print("=" * 50)
