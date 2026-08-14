# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest
from ai_org_engine.reorganization.reorg_engine import ReorganizationEngine, ReorgProposal

class MockOrg:
    def __init__(self, version=1):
        self.version = version

class MockRegistry:
    def __init__(self):
        self.orgs = {}
        self.deployments = []
    
    def get(self, org_id):
        return self.orgs.get(org_id)
        
    def deploy_role(self, org_id, role_def_id, instance_name, team_id):
        self.deployments.append((org_id, role_def_id, instance_name, team_id))

@pytest.fixture
def registry():
    reg = MockRegistry()
    reg.orgs['org-1'] = MockOrg(version=1)
    return reg

@pytest.fixture
def engine(registry):
    return ReorganizationEngine(registry)

def test_propose_add_role(engine):
    proposal = engine.propose_add_role("org-1", "role-def-1", "Dev 1", "team-1", "Need more devs")
    assert isinstance(proposal, ReorgProposal)
    assert proposal.status == 'PENDING'
    assert len(proposal.proposed_changes) == 1
    assert proposal.proposed_changes[0].change_type == 'add_role'

def test_propose_remove_role(engine):
    proposal = engine.propose_remove_role("org-1", "role-inst-1", "Role no longer needed")
    assert isinstance(proposal, ReorgProposal)
    assert proposal.status == 'PENDING'
    assert len(proposal.proposed_changes) == 1
    assert proposal.proposed_changes[0].change_type == 'remove_role'

def test_assess_impact(engine):
    proposal = engine.propose_add_role("org-1", "role-def-1", "Dev 1", "team-1", "Need more devs")
    impact = engine.assess_impact(proposal)
    assert impact['risk'] == 'LOW'
    
    proposal2 = engine.propose_remove_role("org-1", "role-inst-1", "Role no longer needed")
    impact2 = engine.assess_impact(proposal2)
    assert impact2['risk'] == 'MEDIUM'

def test_approve_changes_status(engine):
    proposal = engine.propose_add_role("org-1", "role-def-1", "Dev 1", "team-1", "Need more devs")
    engine.approve(proposal.id, "admin")
    
    assert engine._proposals[proposal.id].status == 'APPROVED'
    assert engine._proposals[proposal.id].reviewed_by == "admin"

def test_apply_approved_proposal_success(engine, registry):
    proposal = engine.propose_add_role("org-1", "role-def-1", "Dev 1", "team-1", "Need more devs")
    engine.approve(proposal.id)
    
    result = engine.apply(proposal.id)
    assert result.success is True
    assert result.changes_applied == 1
    assert result.changes_failed == 0
    assert len(registry.deployments) == 1

def test_apply_unapproved_proposal_raises_error(engine):
    proposal = engine.propose_add_role("org-1", "role-def-1", "Dev 1", "team-1", "Need more devs")
    
    with pytest.raises(ValueError, match="Can only apply APPROVED proposals"):
        engine.apply(proposal.id)

def test_apply_increments_org_version(engine, registry):
    proposal = engine.propose_add_role("org-1", "role-def-1", "Dev 1", "team-1", "Need more devs")
    engine.approve(proposal.id)
    
    org = registry.get("org-1")
    initial_version = org.version
    
    result = engine.apply(proposal.id)
    assert result.new_org_version == initial_version + 1
    assert org.version == initial_version + 1

def test_get_structural_diff(engine):
    v1 = {'a': 1, 'b': 2, 'c': 3}
    v2 = {'a': 1, 'b': 99, 'd': 4}
    
    diff = engine.get_structural_diff(v1, v2)
    assert 'd' in diff['added']
    assert 'c' in diff['removed']
    assert 'b' in diff['changed']
    assert 'a' not in diff['changed']
