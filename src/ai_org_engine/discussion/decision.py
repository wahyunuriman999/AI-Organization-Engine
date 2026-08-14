# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Decision phase for resolving discussions."""

from dataclasses import dataclass, field
from typing import List, Any
from .review_phase import ReviewSummary

@dataclass
class Decision:
    decision: str
    rationale: str
    authority_used: str

@dataclass
class DecisionResult:
    decision: str
    rationale: str
    consensus_level: float
    proposals: List[Any]
    challenges: List[Any]
    dissenting_opinions: List[Any]
    authority_used: str
    escalated: bool

class DecisionPhase:
    """Calculates consensus and makes decisions."""
    
    async def make_decision(self, discussion: Any, review_summary: ReviewSummary, governance: Any) -> DecisionResult:
        # Calculate consensus: count supports vs challenges
        total_positions = len(review_summary.positions)
        challenges = [p for p in review_summary.positions if hasattr(p, 'concern')]
        proposals = [p for p in review_summary.positions if hasattr(p, 'content')]
        
        consensus_level = 1.0
        if total_positions > 0:
            consensus_level = (len(proposals) - len(challenges)) / len(proposals) if len(proposals) > 0 else 0
            
        escalated = False
        if consensus_level < 0.6:
            escalated = True
            
        # Veto check logic simulated
        for c in challenges:
            if c.authority_type == "VETO":
                escalated = True
                
        return DecisionResult(
            decision="Approved implementation" if not escalated else "Needs Escalation",
            rationale="Consensus reached" if not escalated else "Deadlocked",
            consensus_level=consensus_level,
            proposals=proposals,
            challenges=challenges,
            dissenting_opinions=challenges,
            authority_used="DEFAULT",
            escalated=escalated
        )
        
    def record_decision(self, decision: str, rationale: str, authority_used: str) -> Decision:
        return Decision(decision=decision, rationale=rationale, authority_used=authority_used)
