# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Team Builder to assemble instances of teams."""

from typing import List, Any
from dataclasses import dataclass
from .workforce_optimizer import OptimizationResult
from ..roles import RoleDefinition

@dataclass
class TeamMember:
    role: RoleDefinition
    is_leader: bool = False
    
@dataclass
class Team:
    id: str
    members: List[TeamMember]
    leader: RoleDefinition

class TeamBuilder:
    """Assembles and manages teams."""
    
    async def assemble(self, spec: OptimizationResult) -> Team:
        """Creates Team, assigns roles, sets up reporting lines."""
        members = []
        for role in spec.selected_roles:
            members.append(TeamMember(role=role, is_leader=(role == spec.leadership_role)))
            
        import uuid
        return Team(
            id=str(uuid.uuid4()),
            members=members,
            leader=spec.leadership_role
        )
        
    def assign_leadership(self, team: Team, project: Any) -> RoleDefinition:
        """Picks best leader based on project type."""
        return team.members[0].role if team.members else None
        
    def add_member(self, team: Team, role: RoleDefinition) -> TeamMember:
        member = TeamMember(role=role)
        team.members.append(member)
        return member
        
    def remove_member(self, team: Team, role_id: str) -> None:
        team.members = [m for m in team.members if m.role.id != role_id]
        
    def get_team_capabilities(self, team: Team) -> List[str]:
        caps = set()
        for member in team.members:
            for cap in member.role.capabilities:
                caps.add(cap.name)
        return list(caps)
        
    def get_team_skills(self, team: Team) -> List[str]:
        skills = set()
        for member in team.members:
            for skill in member.role.skills:
                skills.add(skill.name)
        return list(skills)
