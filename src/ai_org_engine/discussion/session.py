# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Discussion Session orchestration."""

from dataclasses import dataclass, field
from typing import List, Any, Dict
from enum import Enum
import uuid

from .proposal import ProposalPhase, Proposal
from .challenge import ChallengePhase, Challenge
from .review_phase import ReviewPhase, ReviewSummary
from .decision import DecisionPhase, DecisionResult
from .escalation import EscalationHandler

class DiscussionStatus(Enum):
    PROPOSING = "PROPOSING"
    CHALLENGING = "CHALLENGING"
    REVIEWING = "REVIEWING"
    DECIDING = "DECIDING"
    COMPLETED = "COMPLETED"
    ESCALATED = "ESCALATED"

@dataclass
class Discussion:
    id: str
    topic: str
    project_id: str
    status: DiscussionStatus


@dataclass
class DiscussionResult:
    """Top-level result returned after a full discussion session completes."""
    discussion_id: str
    topic: str
    status: DiscussionStatus
    decision: str
    rationale: str
    consensus_level: float
    authority_used: str
    escalated: bool
    veto_exercised: bool = False

class DiscussionEngine:
    """Main discussion orchestrator."""
    
    def __init__(self, proposal_phase: ProposalPhase, challenge_phase: ChallengePhase,
                 review_phase: ReviewPhase, decision_phase: DecisionPhase,
                 escalation_handler: EscalationHandler, governance: Any):
        self.proposal_phase = proposal_phase
        self.challenge_phase = challenge_phase
        self.review_phase = review_phase
        self.decision_phase = decision_phase
        self.escalation_handler = escalation_handler
        self.governance = governance
        self.sessions = {}
        
    async def run_discussion(self, team: Any, project: Any) -> DecisionResult:
        """Helper to run a full discussion immediately."""
        discussion = self.start(team, project, project.objective)
        return await self.run_full_discussion(discussion, team)

    def start(self, team: Any, project: Any, topic: str) -> Discussion:
        discussion = Discussion(
            id=str(uuid.uuid4()),
            topic=topic,
            project_id=project.id,
            status=DiscussionStatus.PROPOSING
        )
        self.sessions[discussion.id] = discussion
        return discussion
        
    async def run_full_discussion(self, discussion: Discussion, team: Any) -> DecisionResult:
        # Phase 1: Propose
        discussion.status = DiscussionStatus.PROPOSING
        proposals = await self.proposal_phase.generate_proposals(discussion, team)
        
        # Phase 2: Challenge
        discussion.status = DiscussionStatus.CHALLENGING
        challenges = await self.challenge_phase.generate_challenges(discussion, proposals, team)
        
        # Phase 3: Review
        discussion.status = DiscussionStatus.REVIEWING
        review_summary = await self.review_phase.synthesize(proposals, challenges)
        
        # Phase 4: Decide
        discussion.status = DiscussionStatus.DECIDING
        decision = await self.decision_phase.make_decision(discussion, review_summary, self.governance)
        
        if decision.escalated:
            discussion.status = DiscussionStatus.ESCALATED
            escalation = await self.escalation_handler.handle_escalation(discussion, "Consensus failed", self.governance)
            decision.decision = escalation.final_decision
            
        discussion.status = DiscussionStatus.COMPLETED
        return decision

    def get_status(self, discussion_id: str) -> DiscussionStatus:
        return self.sessions[discussion_id].status
        
    def inject_human_input(self, discussion_id: str, message: str) -> None:
        """Inject human input into a discussion."""
        pass

class DiscussionSession:
    """Wrapper for an active discussion session."""
    pass
