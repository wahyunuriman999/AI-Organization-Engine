</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List, Dict, Any

class SkillMatcher:
    """Matches tasks to skills and skills to roles."""
    
    def __init__(self, registry):
        self.registry = registry

    def match_task_to_skills(self, task_capabilities: List[str]) -> List[Any]:
        """Find skills covering the required task capabilities."""
        matched = set()
        for cap in task_capabilities:
            skills = self.registry.find_by_capability(cap)
            for s in skills:
                matched.add(s)
        return list(matched)

    def match_skills_to_roles(self, skills: List[str], role_registry) -> List[Any]:
        """Find roles that possess the required skills."""
        matched_roles = []
        for role in role_registry.list_all():
            if any(s in role.required_skills for s in skills):
                matched_roles.append(role)
        return matched_roles

    def calculate_skill_coverage(self, required: List[str], available: List[str]) -> float:
        """Calculate percentage of required skills covered by available skills."""
        if not required:
            return 100.0
        covered = len([s for s in required if s in available])
        return (covered / len(required)) * 100.0

    def identify_skill_gaps(self, required: List[str], team_skills: List[str]) -> List[str]:
        """Identify skills required but missing from team skills."""
        return [s for s in required if s not in team_skills]\n