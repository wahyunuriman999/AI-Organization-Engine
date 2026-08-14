# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from dataclasses import dataclass, field
from typing import List, Dict, Set, Optional, Any
from enum import Enum

from ..roles.base_role import RoleDefinition, RoleLevel


class RiskLevel(Enum):
    LOW = 'LOW'
    MEDIUM = 'MEDIUM'
    HIGH = 'HIGH'
    CRITICAL = 'CRITICAL'


@dataclass
class RejectedCandidate:
    """Why a candidate role was not selected."""
    role_id: str
    role_title: str
    reason: str
    coverage_offered: int  # how many uncovered caps it would have covered


@dataclass
class OptimizationResult:
    """P1.6 Deterministic Engine Contract output."""
    selected_roles: List[RoleDefinition]
    coverage_score: float  # 0.0 - 1.0
    uncovered_capabilities: List[str]
    authority_gaps: List[str]
    risk_gaps: List[str]
    rejected_candidates: List[RejectedCandidate]
    selection_reasons: Dict[str, str]  # role_id -> why selected
    optimization_metrics: Dict[str, Any]
    leadership_role: Optional[RoleDefinition]
    risk_assessment: RiskLevel


class WorkforceOptimizer:
    """Deterministic workforce optimizer using greedy set-cover.
    
    P1 scope: Greedy Set Cover + Authority Coverage + Risk Coverage.
    NOT P4 scope (cost, latency, workload, cross-project).
    """
    
    # Authority types that must be present in team
    REQUIRED_AUTHORITY_COVERAGE = ['approval', 'decision']
    # For high-risk projects, these domains need coverage
    HIGH_RISK_DOMAINS = ['security', 'compliance', 'data_privacy']
    
    def __init__(self, governance: Any = None):
        self.governance = governance
    
    def optimize(
        self,
        required_capabilities: List[str],
        candidate_roles: List[RoleDefinition],
        project_context: Dict[str, Any] = None
    ) -> OptimizationResult:
        """Find minimum competent team. DETERMINISTIC for same inputs.
        
        Algorithm:
        1. Sort candidates deterministically (by id) for reproducibility
        2. Greedy set-cover: pick role covering most uncovered capabilities
        3. Check authority coverage (need someone who can approve)
        4. Check risk coverage (need security if high-risk)
        5. Select leadership (highest hierarchical level)
        6. Return structured result with evidence
        """
        if project_context is None:
            project_context = {}
        
        risk_level = project_context.get('risk_level', 'MEDIUM')
        complexity = project_context.get('complexity', 'MEDIUM')
        
        # Sort candidates deterministically
        sorted_candidates = sorted(candidate_roles, key=lambda r: r.id)
        
        # Phase 1: Greedy Set Cover
        selected = []
        selection_reasons = {}
        rejected = []
        uncovered = set(required_capabilities)
        remaining = list(sorted_candidates)
        
        while uncovered and remaining:
            # Score each candidate by how many uncovered caps it covers
            best = None
            best_score = 0
            
            for candidate in remaining:
                role_caps = set(candidate.capabilities)
                coverage = len(role_caps & uncovered)
                # Tiebreaker: prefer higher seniority (lower hierarchical_level)
                # Encode as score: coverage * 1000 - hierarchical_level
                score = coverage * 1000 - candidate.hierarchical_level
                if coverage > 0 and score > best_score:
                    best = candidate
                    best_score = score
            
            if best is None:
                # No more candidates can cover any uncovered capability
                for r in remaining:
                    rejected.append(RejectedCandidate(
                        role_id=r.id, role_title=r.title,
                        reason='Does not cover any required capability',
                        coverage_offered=0
                    ))
                break
            
            # Select this candidate
            role_caps = set(best.capabilities)
            newly_covered = role_caps & uncovered
            selection_reasons[best.id] = (
                f"Covers {len(newly_covered)} capabilities: "
                f"{', '.join(sorted(newly_covered)[:5])}"
            )
            selected.append(best)
            uncovered -= newly_covered
            remaining.remove(best)
        
        # Record rejected candidates
        for r in remaining:
            role_caps = set(r.capabilities)
            potential_coverage = len(role_caps & set(required_capabilities))
            rejected.append(RejectedCandidate(
                role_id=r.id, role_title=r.title,
                reason='Already covered by selected roles',
                coverage_offered=potential_coverage
            ))
        
        # Phase 2: Authority Coverage
        authority_gaps = self._check_authority_coverage(selected)
        if authority_gaps:
            # Try to add a role with approval authority
            for candidate in sorted_candidates:
                if candidate not in selected:
                    auth_types = candidate.authority_types
                    has_approval = any(
                        k in ['approval', 'decision'] 
                        for k in auth_types.keys()
                    )
                    if has_approval and candidate.level in [RoleLevel.MANAGER, RoleLevel.DIRECTOR, RoleLevel.EXECUTIVE]:
                        selected.append(candidate)
                        selection_reasons[candidate.id] = (
                            f"Added for authority coverage: has {list(auth_types.keys())} authority"
                        )
                        authority_gaps = self._check_authority_coverage(selected)
                        break
        
        # Phase 3: Risk Coverage
        risk_gaps = []
        if risk_level in ['HIGH', 'CRITICAL']:
            risk_gaps = self._check_risk_coverage(selected)
            if risk_gaps:
                for candidate in sorted_candidates:
                    if candidate not in selected:
                        if any(d in candidate.domain_authority for d in self.HIGH_RISK_DOMAINS):
                            selected.append(candidate)
                            selection_reasons[candidate.id] = (
                                f"Added for risk coverage: covers {candidate.domain_authority}"
                            )
                            risk_gaps = self._check_risk_coverage(selected)
                            if not risk_gaps:
                                break
        
        # Select leadership
        leadership = None
        if selected:
            leadership = min(selected, key=lambda r: r.hierarchical_level)
        
        # Calculate final coverage
        all_covered = set()
        for r in selected:
            all_covered.update(r.capabilities)
        covered_required = all_covered & set(required_capabilities)
        coverage_score = len(covered_required) / len(required_capabilities) if required_capabilities else 1.0
        
        # Risk assessment
        if coverage_score < 0.8 or authority_gaps or risk_gaps:
            overall_risk = RiskLevel.HIGH
        elif coverage_score < 0.95:
            overall_risk = RiskLevel.MEDIUM
        else:
            overall_risk = RiskLevel.LOW
        
        return OptimizationResult(
            selected_roles=selected,
            coverage_score=coverage_score,
            uncovered_capabilities=sorted(uncovered),
            authority_gaps=authority_gaps,
            risk_gaps=risk_gaps,
            rejected_candidates=rejected,
            selection_reasons=selection_reasons,
            optimization_metrics={
                'total_candidates': len(candidate_roles),
                'selected_count': len(selected),
                'rejected_count': len(rejected),
                'coverage_score': coverage_score,
                'required_capabilities_count': len(required_capabilities),
                'covered_count': len(covered_required),
                'uncovered_count': len(uncovered),
                'complexity': complexity,
                'risk_level': risk_level,
            },
            leadership_role=leadership,
            risk_assessment=overall_risk
        )
    
    def _check_authority_coverage(self, team: List[RoleDefinition]) -> List[str]:
        """Check if team has required authority types."""
        gaps = []
        team_authority_types = set()
        for r in team:
            team_authority_types.update(r.authority_types.keys())
        
        for required in self.REQUIRED_AUTHORITY_COVERAGE:
            if required not in team_authority_types:
                gaps.append(f"Missing {required} authority in team")
        
        # Also check: at least one person at MANAGER level or above
        has_leadership = any(
            r.level in [RoleLevel.EXECUTIVE, RoleLevel.DIRECTOR, RoleLevel.MANAGER]
            for r in team
        )
        if not has_leadership:
            gaps.append("No leadership-level role in team")
        
        return gaps
    
    def _check_risk_coverage(self, team: List[RoleDefinition]) -> List[str]:
        """For high-risk projects, ensure security/compliance coverage."""
        gaps = []
        team_domains = set()
        for r in team:
            team_domains.update(r.domain_authority)
        
        for domain in self.HIGH_RISK_DOMAINS:
            if domain not in team_domains:
                gaps.append(f"No coverage for high-risk domain: {domain}")
        
        # Check veto power availability
        has_veto = any(r.can_veto_in_domains for r in team)
        if not has_veto:
            gaps.append("No role with veto power for risk mitigation")
        
        return gaps
    
    def suggest_expansion(
        self, 
        current_result: OptimizationResult,
        remaining_candidates: List[RoleDefinition],
        budget_tier: str = 'STANDARD'
    ) -> List[RoleDefinition]:
        """Suggest optional additions for resilience."""
        suggestions = []
        
        # If there are uncovered capabilities, suggest roles for them
        if current_result.uncovered_capabilities:
            for candidate in remaining_candidates:
                role_caps = set(candidate.capabilities)
                covers_gaps = role_caps & set(current_result.uncovered_capabilities)
                if covers_gaps:
                    suggestions.append(candidate)
        
        # Budget-based limits
        max_suggestions = {'LOW': 1, 'STANDARD': 3, 'HIGH': 5}.get(budget_tier, 3)
        return suggestions[:max_suggestions]
