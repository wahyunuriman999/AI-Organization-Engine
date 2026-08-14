# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
from typing import Optional, List, Dict, Any
from .entities import (
    Organization, OrganizationStatus, Department, Team, RoleInstance, 
    AuthorityGrant, ReportingRelationship, ReportingRelationshipType, RoleInstanceStatus
)

class OrganizationRegistry:
    def __init__(self):
        self.organizations: Dict[str, Organization] = {}
        self.departments: Dict[str, Department] = {}
        self.teams: Dict[str, Team] = {}
        self.role_instances: Dict[str, RoleInstance] = {}
        self.authority_grants: Dict[str, AuthorityGrant] = {}
        self.reporting_relationships: Dict[str, ReportingRelationship] = {}

    def create(self, name: str, objective: str, complexity: str = 'MEDIUM', risk_level: str = 'MEDIUM') -> Organization:
        org = Organization(name=name, objective=objective, complexity=complexity, risk_level=risk_level)
        self.organizations[org.id] = org
        return org

    def get(self, org_id: str) -> Optional[Organization]:
        return self.organizations.get(org_id)

    def add_department(self, org_id: str, dept_name: str, responsibilities: List[str] = None) -> Department:
        dept = Department(organization_id=org_id, name=dept_name, responsibilities=responsibilities or [])
        self.departments[dept.id] = dept
        org = self.get(org_id)
        if org:
            org.departments.append(dept)
        return dept

    def add_team(self, dept_id: str, team_name: str, objective: str) -> Team:
        dept = self.departments.get(dept_id)
        if not dept:
            raise ValueError(f"Department {dept_id} not found")
        team = Team(department_id=dept_id, organization_id=dept.organization_id, name=team_name, objective=objective)
        self.teams[team.id] = team
        dept.teams.append(team)
        return team

    def deploy_role(self, org_id: str, role_def_id: str, instance_name: str, team_id: Optional[str] = None) -> RoleInstance:
        role = RoleInstance(
            organization_id=org_id, 
            role_definition_id=role_def_id, 
            instance_name=instance_name,
            team_id=team_id
        )
        if team_id:
            team = self.teams.get(team_id)
            if team:
                role.department_id = team.department_id
                team.role_instances.append(role)
        self.role_instances[role.id] = role
        return role

    def assign_authority(self, role_instance_id: str, authority_type: str, domain_scope: List[str], granted_by: Optional[str] = None) -> AuthorityGrant:
        grant = AuthorityGrant(
            role_instance_id=role_instance_id,
            authority_type=authority_type,
            domain_scope=domain_scope,
            granted_by=granted_by
        )
        self.authority_grants[grant.id] = grant
        role = self.role_instances.get(role_instance_id)
        if role:
            role.authority_grants.append(grant)
        return grant

    def add_reporting_relationship(self, subordinate_id: str, superior_id: str, rel_type: ReportingRelationshipType = ReportingRelationshipType.DIRECT) -> ReportingRelationship:
        rel = ReportingRelationship(
            subordinate_role_instance_id=subordinate_id,
            superior_role_instance_id=superior_id,
            relationship_type=rel_type
        )
        self.reporting_relationships[rel.id] = rel
        return rel

    def get_org_structure(self, org_id: str) -> Dict[str, Any]:
        org = self.get(org_id)
        if not org:
            return {}
        
        structure = {
            "id": org.id,
            "name": org.name,
            "status": org.status.value,
            "departments": []
        }
        for dept in org.departments:
            dept_info = {
                "id": dept.id,
                "name": dept.name,
                "teams": []
            }
            for team in dept.teams:
                team_info = {
                    "id": team.id,
                    "name": team.name,
                    "roles": [{"id": r.id, "name": r.instance_name} for r in team.role_instances]
                }
                dept_info["teams"].append(team_info)
            structure["departments"].append(dept_info)
        return structure

    def transition_org(self, org_id: str, new_status: OrganizationStatus) -> bool:
        org = self.get(org_id)
        if not org:
            return False
        try:
            org.transition_to(new_status)
            return True
        except ValueError:
            return False
