# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Workforce Optimizer for building minimum competent teams."""

from dataclasses import dataclass
from typing import List, Dict, Any
from enum import Enum

from .capability_engine import Capability
from ..roles import RoleDefinition

class RiskLevel(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

@dataclass
class TeamSpecification:
    core_roles: List[RoleDefinition]
    optional_roles: List[RoleDefinition]
    leadership_role: RoleDefinition
    justification: Dict[str, str]
    coverage_score: float
    risk_assessment: RiskLevel

class WorkforceOptimizer:
    """Optimizes team structure for capabilities and risk."""
    
    def __init__(self, governance: Any):
        self.governance = governance
        
    async def optimize(self, capabilities: List[Capability], candidate_roles: List[RoleDefinition], project: Any) -> TeamSpecification:
        """Finds MINIMUM COMPETENT TEAM."""
        core_roles = self._minimize_team(candidate_roles, capabilities)
        optional = self.suggest_expansion(core_roles, "STANDARD")
        
        coverage = self._calculate_coverage(core_roles, capabilities)
        risk = self._assess_team_risk(core_roles, project)
        
        leader = core_roles[0] if core_roles else None
        justifications = {r.id: "Core requirement" for r in core_roles}
        
        return TeamSpecification(
            core_roles=core_roles,
            optional_roles=optional,
            leadership_role=leader,
            justification=justifications,
            coverage_score=coverage,
            risk_assessment=risk
        )
        
    def _calculate_coverage(self, team: List[RoleDefinition], required: List[Capability]) -> float:
        if not required: return 1.0
        covered = 0
        team_caps = {c.name for role in team for c in role.capabilities}
        for req in required:
            if req.name in team_caps:
                covered += 1
        return covered / len(required)
        
    def _assess_team_risk(self, team: List[RoleDefinition], project: Any) -> RiskLevel:
        if not self._check_authority_coverage(team):
            return RiskLevel.HIGH
        return RiskLevel.LOW
        
    def _check_authority_coverage(self, team: List[RoleDefinition]) -> bool:
        """Does team have needed approvers?"""
        # Simplified check
        for role in team:
            if hasattr(role, 'authority_level') and role.authority_level in ['APPROVER', 'DIRECTOR']:
                return True
        return False
        
    def _minimize_team(self, candidates: List[RoleDefinition], requirements: List[Capability]) -> List[RoleDefinition]:
        """Greedy algorithm for minimum competent team."""
        team = []
        uncovered = set(r.name for r in requirements if r.priority in ["CRITICAL", "HIGH"])
        
        candidates_pool = list(candidates)
        while uncovered and candidates_pool:
            # Find candidate covering most uncovered
            best_candidate = None
            best_coverage = 0
            
            for candidate in candidates_pool:
                caps = set(c.name for c in candidate.capabilities)
                coverage = len(caps.intersection(uncovered))
                if coverage > best_coverage:
                    best_coverage = coverage
                    best_candidate = candidate
                    
            if best_candidate:
                team.append(best_candidate)
                candidates_pool.remove(best_candidate)
                caps = set(c.name for c in best_candidate.capabilities)
                uncovered -= caps
            else:
                break
                
        # Add authority if missing
        if not self._check_authority_coverage(team):
            for candidate in candidates:
                if candidate not in team and hasattr(candidate, 'authority_level') and candidate.authority_level in ['APPROVER', 'DIRECTOR']:
                    team.append(candidate)
                    break
                    
        return team
        
    def suggest_expansion(self, current_team: List[RoleDefinition], budget_tier: str) -> List[RoleDefinition]:
        """Suggest optional additions based on budget."""
        return []
