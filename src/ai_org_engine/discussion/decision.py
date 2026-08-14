# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from dataclasses import dataclass, field
from typing import List, Any, Optional, Dict
from .review_phase import ReviewSummary


@dataclass
class DecisionResult:
    """P1.6 Deterministic contract for discussion decisions."""
    decision: str
    rationale: str
    consensus_level: float
    authority_type: str  # Which authority type was used
    authority_holder: Optional[str]  # Title of the decision maker
    authority_rationale: str  # Why this person/type decided
    proposals_considered: int
    challenges_raised: int
    veto_exercised: bool
    veto_by: Optional[str]  # Title of who vetoed
    escalated: bool
    escalation_reason: Optional[str]
    accountability_holder: Optional[str]  # Who is accountable for outcome
    dissenting_opinions: List[str]
    evidence: Dict[str, Any]  # Structured evidence for audit


class DecisionPhase:
    """Makes authority-backed decisions from discussion review summaries."""
    
    def __init__(self, authority_engine=None):
        self.authority_engine = authority_engine
    
    async def make_decision(
        self, 
        discussion: Any, 
        review_summary: ReviewSummary, 
        governance: Any,
        participants: List[Any] = None,
        decision_type: str = 'technical',
        domain: str = 'general'
    ) -> DecisionResult:
        """Make an authority-backed decision.
        
        Flow:
        1. Calculate consensus from review positions
        2. Check for vetoes
        3. Resolve authority for decision type
        4. If consensus >= threshold AND no veto: approve
        5. If consensus < threshold: escalate
        6. If veto exercised: block and escalate
        7. Record accountability
        """
        if participants is None:
            participants = []
        
        proposals_count = len(getattr(review_summary, 'proposals', []) or [])
        challenges_count = len(getattr(review_summary, 'challenges', []) or [])
        positions = getattr(review_summary, 'positions', []) or []
        
        # Calculate consensus
        total = proposals_count + challenges_count
        consensus_level = proposals_count / total if total > 0 else 1.0
        
        # Check for vetoes
        veto_exercised = False
        veto_by = None
        for pos in positions:
            if hasattr(pos, 'authority_type') and pos.authority_type == 'VETO':
                veto_exercised = True
                veto_by = getattr(pos, 'role_title', 'Unknown')
                break
        
        # Also check via authority engine
        if self.authority_engine and participants:
            for p in participants:
                veto_check = self.authority_engine.check_veto_power(p, domain)
                if veto_check.has_veto and challenges_count > 0:
                    # If a veto holder raised a challenge, treat as veto
                    veto_exercised = True
                    veto_by = p.title
                    break
        
        # Resolve authority
        authority_type = 'organizational'
        authority_holder = None
        authority_rationale = 'Default'
        
        if self.authority_engine and participants:
            resolution = self.authority_engine.resolve_authority(
                topic=discussion.topic if hasattr(discussion, 'topic') else 'discussion',
                participants=participants,
                decision_type=decision_type,
                domain=domain
            )
            authority_type = resolution.authority_type.value
            if resolution.primary_authority:
                authority_holder = resolution.primary_authority.title
            authority_rationale = resolution.rationale
        
        # Determine outcome
        escalated = False
        escalation_reason = None
        decision = ''
        rationale = ''
        
        if veto_exercised:
            escalated = True
            escalation_reason = f"Veto exercised by {veto_by}"
            decision = 'BLOCKED'
            rationale = f"Decision blocked by veto from {veto_by}. Requires governance review."
        elif consensus_level < 0.6:
            escalated = True
            escalation_reason = f"Low consensus ({consensus_level:.1%})"
            decision = 'ESCALATED'
            rationale = f"Consensus too low ({consensus_level:.1%}). Escalating to higher authority."
        else:
            decision = 'APPROVED'
            rationale = (
                f"Consensus reached ({consensus_level:.1%}) with {authority_type} authority. "
                f"Decision maker: {authority_holder or 'collective'}."
            )
        
        # Determine accountability
        accountability_holder = authority_holder
        
        # Dissenting opinions
        dissenting = []
        for pos in positions:
            if hasattr(pos, 'concern') and pos.concern:
                dissenting.append(str(pos.concern))
        
        return DecisionResult(
            decision=decision,
            rationale=rationale,
            consensus_level=consensus_level,
            authority_type=authority_type,
            authority_holder=authority_holder,
            authority_rationale=authority_rationale,
            proposals_considered=proposals_count,
            challenges_raised=challenges_count,
            veto_exercised=veto_exercised,
            veto_by=veto_by,
            escalated=escalated,
            escalation_reason=escalation_reason,
            accountability_holder=accountability_holder,
            dissenting_opinions=dissenting,
            evidence={
                'consensus_level': consensus_level,
                'proposals_count': proposals_count,
                'challenges_count': challenges_count,
                'authority_type': authority_type,
                'authority_holder': authority_holder,
                'veto_exercised': veto_exercised,
                'veto_by': veto_by,
                'decision_type': decision_type,
                'domain': domain,
            }
        )
