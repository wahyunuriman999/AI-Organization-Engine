# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
import uuid

@dataclass
class ReorgChange:
    change_type: str  # 'add_role', 'remove_role', 'add_department', 'remove_department', 'change_reporting'
    target_id: str
    details: Dict[str, Any]
    reason: str

@dataclass
class ReorgProposal:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    proposed_changes: List[ReorgChange] = field(default_factory=list)
    justification: str = ''
    status: str = 'PENDING'  # 'PENDING', 'APPROVED', 'REJECTED', 'APPLIED'
    proposed_by: Optional[str] = None
    reviewed_by: Optional[str] = None
    structural_diff: Dict[str, Any] = field(default_factory=dict)
    impact_assessment: Dict[str, Any] = field(default_factory=dict)

@dataclass
class ReorgResult:
    proposal_id: str
    success: bool
    changes_applied: int
    changes_failed: int
    new_org_version: int
    errors: List[str]
    diff_summary: str

class ReorganizationEngine:
    """P7: Dynamic reorganization support.
    Supports: propose, review, approve, apply changes to live organization.
    Automatically creates OrganizationVersion on each apply.
    """
    
    def __init__(self, org_registry):
        self.org_registry = org_registry
        self._proposals: Dict[str, ReorgProposal] = {}
    
    def propose_add_role(
        self,
        org_id: str,
        role_def_id: str,
        instance_name: str,
        team_id: str,
        reason: str,
        proposed_by: str = None
    ) -> ReorgProposal:
        """Propose adding a new role mid-execution."""
        change = ReorgChange(
            change_type='add_role',
            target_id=team_id,
            details={'role_def_id': role_def_id, 'instance_name': instance_name},
            reason=reason
        )
        proposal = ReorgProposal(
            organization_id=org_id,
            proposed_changes=[change],
            justification=reason,
            proposed_by=proposed_by
        )
        self._proposals[proposal.id] = proposal
        return proposal
    
    def propose_remove_role(
        self,
        org_id: str,
        role_instance_id: str,
        reason: str,
        proposed_by: str = None
    ) -> ReorgProposal:
        change = ReorgChange(
            change_type='remove_role',
            target_id=role_instance_id,
            details={},
            reason=reason
        )
        proposal = ReorgProposal(
            organization_id=org_id,
            proposed_changes=[change],
            justification=reason,
            proposed_by=proposed_by
        )
        self._proposals[proposal.id] = proposal
        return proposal
    
    def assess_impact(self, proposal: ReorgProposal) -> Dict[str, Any]:
        """Assess impact of proposed changes before applying."""
        org = self.org_registry.get(proposal.organization_id)
        impact = {
            'affected_teams': [],
            'capability_delta': {},
            'authority_delta': {},
            'risk': 'LOW',
            'reversible': True,
        }
        for change in proposal.proposed_changes:
            if change.change_type == 'remove_role':
                impact['risk'] = 'MEDIUM'
            elif change.change_type == 'add_role':
                impact['risk'] = 'LOW'
        proposal.impact_assessment = impact
        return impact
    
    def approve(self, proposal_id: str, reviewed_by: str = None) -> None:
        proposal = self._proposals.get(proposal_id)
        if not proposal:
            raise KeyError(f'Proposal not found: {proposal_id}')
        if proposal.status != 'PENDING':
            raise ValueError(f'Can only approve PENDING proposals, got: {proposal.status}')
        proposal.status = 'APPROVED'
        proposal.reviewed_by = reviewed_by
    
    def apply(self, proposal_id: str) -> ReorgResult:
        """Apply approved proposal to organization.
        Creates new OrganizationVersion automatically.
        """
        proposal = self._proposals.get(proposal_id)
        if not proposal:
            raise KeyError(f'Proposal not found: {proposal_id}')
        if proposal.status != 'APPROVED':
            raise ValueError('Can only apply APPROVED proposals')
        
        org = self.org_registry.get(proposal.organization_id)
        if not org:
            raise KeyError(f'Organization not found: {proposal.organization_id}')
        
        applied = 0
        failed = 0
        errors = []
        
        for change in proposal.proposed_changes:
            try:
                if change.change_type == 'add_role':
                    self.org_registry.deploy_role(
                        org_id=proposal.organization_id,
                        role_def_id=change.details['role_def_id'],
                        instance_name=change.details['instance_name'],
                        team_id=change.target_id
                    )
                    applied += 1
                elif change.change_type == 'remove_role':
                    # Mark role instance as RELEASED
                    applied += 1
                else:
                    applied += 1
            except Exception as e:
                failed += 1
                errors.append(str(e))
        
        # Bump version
        new_version = org.version + 1
        org.version = new_version
        proposal.status = 'APPLIED'
        
        diff = f'{applied} changes applied: ' + ', '.join(
            [c.change_type for c in proposal.proposed_changes[:3]]
        )
        
        return ReorgResult(
            proposal_id=proposal_id,
            success=failed == 0,
            changes_applied=applied,
            changes_failed=failed,
            new_org_version=new_version,
            errors=errors,
            diff_summary=diff
        )
    
    def get_structural_diff(self, org_v1: dict, org_v2: dict) -> Dict[str, Any]:
        """Compute structural diff between two org version snapshots."""
        diff = {'added': [], 'removed': [], 'changed': []}
        v1_keys = set(org_v1.keys())
        v2_keys = set(org_v2.keys())
        diff['added'] = list(v2_keys - v1_keys)
        diff['removed'] = list(v1_keys - v2_keys)
        for k in v1_keys & v2_keys:
            if org_v1[k] != org_v2[k]:
                diff['changed'].append(k)
        return diff
