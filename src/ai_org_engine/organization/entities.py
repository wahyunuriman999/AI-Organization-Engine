# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
from enum import Enum
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
import uuid
from datetime import datetime, timezone

class OrganizationStatus(Enum):
    FORMING = 'FORMING'
    STAFFING = 'STAFFING'
    OPERATING = 'OPERATING'
    REVIEWING = 'REVIEWING'
    COMPLETED = 'COMPLETED'
    FAILED = 'FAILED'

class RoleInstanceStatus(Enum):
    ASSIGNED = 'ASSIGNED'
    ACTIVE = 'ACTIVE'
    BLOCKED = 'BLOCKED'
    COMPLETED = 'COMPLETED'
    RELEASED = 'RELEASED'

class ReportingRelationshipType(Enum):
    DIRECT = 'DIRECT'
    DOTTED = 'DOTTED'
    FUNCTIONAL = 'FUNCTIONAL'

class WorkstreamStatus(Enum):
    PLANNED = 'PLANNED'
    ACTIVE = 'ACTIVE'
    BLOCKED = 'BLOCKED'
    COMPLETED = 'COMPLETED'

class CapabilityCoverageStatus(Enum):
    COVERED = 'COVERED'
    PARTIAL = 'PARTIAL'
    UNCOVERED = 'UNCOVERED'

@dataclass
class Organization:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    name: str = ''
    objective: str = ''
    version: int = 1
    status: OrganizationStatus = OrganizationStatus.FORMING
    complexity: str = 'MEDIUM'
    risk_level: str = 'MEDIUM'
    departments: List['Department'] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def transition_to(self, new_status: OrganizationStatus) -> None:
        valid = {
            OrganizationStatus.FORMING: [OrganizationStatus.STAFFING, OrganizationStatus.FAILED],
            OrganizationStatus.STAFFING: [OrganizationStatus.OPERATING, OrganizationStatus.FORMING, OrganizationStatus.FAILED],
            OrganizationStatus.OPERATING: [OrganizationStatus.REVIEWING, OrganizationStatus.FAILED],
            OrganizationStatus.REVIEWING: [OrganizationStatus.COMPLETED, OrganizationStatus.OPERATING],
            OrganizationStatus.COMPLETED: [],
            OrganizationStatus.FAILED: [],
        }
        if new_status not in valid.get(self.status, []):
            raise ValueError(f'Invalid transition: {self.status} -> {new_status}')
        self.status = new_status

@dataclass
class OrganizationVersion:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    version_number: int = 1
    structure_snapshot: Dict[str, Any] = field(default_factory=dict)
    reason_for_change: str = ''
    changed_by: Optional[str] = None
    changed_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

@dataclass
class Department:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    name: str = ''
    leader_role_instance_id: Optional[str] = None
    responsibilities: List[str] = field(default_factory=list)
    teams: List['Team'] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Team:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    department_id: str = ''
    organization_id: str = ''
    name: str = ''
    objective: str = ''
    role_instances: List['RoleInstance'] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class RoleInstance:
    """A RoleDefinition deployed into an Organization."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    role_definition_id: str = ''
    instance_name: str = ''  # e.g. 'backend-eng-01'
    status: RoleInstanceStatus = RoleInstanceStatus.ASSIGNED
    team_id: Optional[str] = None
    department_id: Optional[str] = None
    authority_grants: List['AuthorityGrant'] = field(default_factory=list)
    skill_assignments: List['SkillAssignment'] = field(default_factory=list)
    work_assignments: List['WorkAssignment'] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class SkillAssignment:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    role_instance_id: str = ''
    skill_id: str = ''
    proficiency_level: int = 3  # 1-5
    verified: bool = False

@dataclass
class AuthorityGrant:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    role_instance_id: str = ''
    authority_type: str = ''  # 'domain', 'veto', 'approval', 'organizational', 'accountability'
    domain_scope: List[str] = field(default_factory=list)
    granted_by: Optional[str] = None
    conditions: List[str] = field(default_factory=list)
    expiry: Optional[str] = None
    is_active: bool = True

@dataclass
class ReportingRelationship:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    subordinate_role_instance_id: str = ''
    superior_role_instance_id: str = ''
    relationship_type: ReportingRelationshipType = ReportingRelationshipType.DIRECT
    effective_from: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    effective_until: Optional[str] = None

@dataclass
class WorkAssignment:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    role_instance_id: str = ''
    task_id: str = ''
    workload_percentage: int = 100  # 0-100%
    priority: str = 'MEDIUM'
    status: str = 'ASSIGNED'

@dataclass
class Workstream:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    name: str = ''
    objective: str = ''
    depends_on: List[str] = field(default_factory=list)  # other workstream IDs
    status: WorkstreamStatus = WorkstreamStatus.PLANNED
    role_instances: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class CapabilityRequirement:
    """First-class entity: a required capability within an organization."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    workstream_id: Optional[str] = None
    capability_name: str = ''
    importance: str = 'REQUIRED'  # 'REQUIRED', 'IMPORTANT', 'NICE_TO_HAVE'
    required_level: int = 3  # 1-5
    deadline: Optional[str] = None
    coverage_status: CapabilityCoverageStatus = CapabilityCoverageStatus.UNCOVERED
    covered_by_role_instance_ids: List[str] = field(default_factory=list)

@dataclass
class WorkforcePlan:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    required_capabilities: List[str] = field(default_factory=list)
    selected_role_instances: List[str] = field(default_factory=list)
    coverage_score: float = 0.0
    justification: str = ''
    approved_by: Optional[str] = None
    approved_at: Optional[str] = None
    status: str = 'DRAFT'  # 'DRAFT', 'APPROVED', 'ACTIVE'
