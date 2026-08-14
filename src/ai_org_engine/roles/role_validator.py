</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass

@dataclass
class ValidationResult:
    is_valid: bool
    errors: list

class RoleValidator:
    """Validates roles."""
    
    def validate_schema(self, role) -> ValidationResult:
        if not role.id or not role.title:
            return ValidationResult(False, ["Missing ID or title."])
        return ValidationResult(True, [])

    def validate_skills_exist(self, role, skill_registry) -> ValidationResult:
        errors = []
        for s_id in role.required_skills:
            if not skill_registry.get_by_id(s_id):
                errors.append(f"Skill {s_id} does not exist.")
        return ValidationResult(len(errors) == 0, errors)

    def validate_authority_consistency(self, role) -> ValidationResult:
        if role.level.value > 2 and len(role.can_veto_in_domains) > 0:
            return ValidationResult(False, ["Non-executives cannot veto."])
        return ValidationResult(True, [])

    def validate_hierarchy(self, role, role_registry) -> ValidationResult:
        if role.reports_to and not role_registry.get_by_id(role.reports_to):
            return ValidationResult(False, [f"Manager {role.reports_to} not found."])
        return ValidationResult(True, [])

    def full_validate(self, role, skill_registry, role_registry) -> ValidationResult:
        res1 = self.validate_schema(role)
        res2 = self.validate_skills_exist(role, skill_registry)
        res3 = self.validate_authority_consistency(role)
        res4 = self.validate_hierarchy(role, role_registry)
        
        errors = res1.errors + res2.errors + res3.errors + res4.errors
        return ValidationResult(len(errors) == 0, errors)\n