</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List, Dict, Optional
from .base_skill import SkillDefinition

class SkillRegistry:
    """Registry for managing skills."""
    
    def __init__(self):
        self._skills: Dict[str, SkillDefinition] = {}

    def register(self, skill: SkillDefinition) -> None:
        """Register a new skill."""
        self._skills[skill.id] = skill

    def get_by_id(self, skill_id: str) -> Optional[SkillDefinition]:
        """Retrieve a skill by its ID."""
        return self._skills.get(skill_id)

    def find_by_category(self, category: str) -> List[SkillDefinition]:
        """Find skills by category prefix."""
        return [s for s in self._skills.values() if s.category.startswith(category)]

    def find_by_capability(self, capability: str) -> List[SkillDefinition]:
        """Find skills that provide a specific capability."""
        return [s for s in self._skills.values() if capability in s.capabilities_provided]

    def search(self, query: str) -> List[SkillDefinition]:
        """Search skills by name, ID or description."""
        q = query.lower()
        return [s for s in self._skills.values() if q in s.name.lower() or q in s.id.lower() or q in s.description.lower()]

    def get_prerequisites(self, skill_id: str) -> List[SkillDefinition]:
        """Get prerequisite skills for a given skill ID."""
        skill = self.get_by_id(skill_id)
        if not skill:
            return []
        prereqs = []
        for p_id in skill.prerequisite_skills:
            p_skill = self.get_by_id(p_id)
            if p_skill:
                prereqs.append(p_skill)
        return prereqs

    def list_all(self) -> List[SkillDefinition]:
        """List all registered skills."""
        return list(self._skills.values())

    def bulk_register(self, skills: List[SkillDefinition]) -> None:
        """Register multiple skills at once."""
        for skill in skills:
            self.register(skill)\n