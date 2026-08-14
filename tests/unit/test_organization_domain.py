# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
import pytest
from ai_org_engine.organization.entities import (
    Organization, OrganizationStatus, RoleInstance, RoleInstanceStatus, 
    Department, Team, AuthorityGrant, ReportingRelationship, ReportingRelationshipType,
    Workstream, WorkstreamStatus, CapabilityRequirement
)
from ai_org_engine.organization.org_registry import OrganizationRegistry

def test_organization_lifecycle_valid_transitions():
    org = Organization()
    assert org.status == OrganizationStatus.FORMING
    org.transition_to(OrganizationStatus.STAFFING)
    assert org.status == OrganizationStatus.STAFFING
    org.transition_to(OrganizationStatus.OPERATING)
    assert org.status == OrganizationStatus.OPERATING
    org.transition_to(OrganizationStatus.REVIEWING)
    assert org.status == OrganizationStatus.REVIEWING
    org.transition_to(OrganizationStatus.COMPLETED)
    assert org.status == OrganizationStatus.COMPLETED

def test_organization_lifecycle_invalid_transitions():
    org = Organization()
    with pytest.raises(ValueError):
        org.transition_to(OrganizationStatus.OPERATING)

def test_role_instance_creation():
    role = RoleInstance(role_definition_id="rd1", instance_name="dev1")
    assert role.status == RoleInstanceStatus.ASSIGNED
    assert role.instance_name == "dev1"

def test_organization_registry_crud():
    registry = OrganizationRegistry()
    org = registry.create("TechOrg", "Build software")
    assert registry.get(org.id) == org
    
    dept = registry.add_department(org.id, "Engineering", ["Development"])
    assert dept.name == "Engineering"
    assert dept in org.departments
    
    team = registry.add_team(dept.id, "Backend", "Build APIs")
    assert team.name == "Backend"
    assert team in dept.teams
    
    role = registry.deploy_role(org.id, "rd1", "backend-1", team.id)
    assert role.instance_name == "backend-1"
    assert role in team.role_instances

def test_authority_grants_are_relational():
    registry = OrganizationRegistry()
    org = registry.create("TechOrg", "Build software")
    role = registry.deploy_role(org.id, "rd1", "leader")
    grant = registry.assign_authority(role.id, "approval", ["deployment"])
    assert grant.role_instance_id == role.id
    assert grant.authority_type == "approval"
    assert grant in role.authority_grants

def test_reporting_relationship_types():
    registry = OrganizationRegistry()
    rel1 = registry.add_reporting_relationship("r1", "r2", ReportingRelationshipType.DIRECT)
    rel2 = registry.add_reporting_relationship("r3", "r4", ReportingRelationshipType.DOTTED)
    rel3 = registry.add_reporting_relationship("r5", "r6", ReportingRelationshipType.FUNCTIONAL)
    assert rel1.relationship_type == ReportingRelationshipType.DIRECT
    assert rel2.relationship_type == ReportingRelationshipType.DOTTED
    assert rel3.relationship_type == ReportingRelationshipType.FUNCTIONAL

def test_workstream_dependency_tracking():
    ws1 = Workstream(name="Database Design")
    ws2 = Workstream(name="API Implementation", depends_on=[ws1.id])
    assert ws1.id in ws2.depends_on
    assert ws2.status == WorkstreamStatus.PLANNED

def test_capability_requirement_coverage():
    req = CapabilityRequirement(capability_name="Python", importance="REQUIRED", required_level=4)
    assert req.importance == "REQUIRED"
    assert req.required_level == 4
    req.covered_by_role_instance_ids.append("r1")
    assert "r1" in req.covered_by_role_instance_ids

def test_registry_get_org_structure():
    registry = OrganizationRegistry()
    org = registry.create("TechOrg", "Build software")
    dept = registry.add_department(org.id, "Engineering")
    team = registry.add_team(dept.id, "Backend", "API")
    role = registry.deploy_role(org.id, "rd1", "dev1", team.id)
    
    structure = registry.get_org_structure(org.id)
    assert structure["name"] == "TechOrg"
    assert len(structure["departments"]) == 1
    assert structure["departments"][0]["name"] == "Engineering"
    assert structure["departments"][0]["teams"][0]["roles"][0]["name"] == "dev1"

def test_registry_transition_org():
    registry = OrganizationRegistry()
    org = registry.create("TechOrg", "Build")
    assert registry.transition_org(org.id, OrganizationStatus.STAFFING) is True
    assert org.status == OrganizationStatus.STAFFING
    # invalid transition
    assert registry.transition_org(org.id, OrganizationStatus.COMPLETED) is False
