</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List, Optional
from .base_role import RoleDefinition

class RoleRegistry:
    """Registry for managing roles."""

    def __init__(self):
        self._roles = {}

    def register(self, role: RoleDefinition) -> None:
        self._roles[role.id] = role

    def get_by_id(self, role_id: str) -> Optional[RoleDefinition]:
        return self._roles.get(role_id)

    def find_by_capability(self, capability: str) -> List[RoleDefinition]:
        return [r for r in self._roles.values() if capability in r.capabilities]

    def find_by_skill(self, skill_id: str) -> List[RoleDefinition]:
        return [r for r in self._roles.values() if skill_id in r.required_skills]

    def find_by_department(self, department: str) -> List[RoleDefinition]:
        return [r for r in self._roles.values() if r.department == department]

    def search(self, query: str) -> List[RoleDefinition]:
        q = query.lower()
        return [r for r in self._roles.values() if q in r.title.lower() or q in r.id.lower()]

    def get_hierarchy(self, role_id: str) -> List[RoleDefinition]:
        chain = []
        current = self.get_by_id(role_id)
        while current and current.reports_to:
            chain.append(current)
            current = self.get_by_id(current.reports_to)
        if current:
            chain.append(current)
        return chain

    def get_direct_reports(self, role_id: str) -> List[RoleDefinition]:
        role = self.get_by_id(role_id)
        if not role:
            return []
        return [self.get_by_id(r_id) for r_id in role.direct_reports if self.get_by_id(r_id)]

    def update_lifecycle(self, role_id: str, new_status, approved_by=None) -> None:
        role = self.get_by_id(role_id)
        if role:
            role.lifecycle_status = new_status

    def list_all(self, status_filter=None) -> List[RoleDefinition]:
        if status_filter:
            return [r for r in self._roles.values() if r.lifecycle_status == status_filter]
        return list(self._roles.values())

    def bulk_register(self, roles: List[RoleDefinition]) -> None:
        for r in roles:
            self.register(r)\n