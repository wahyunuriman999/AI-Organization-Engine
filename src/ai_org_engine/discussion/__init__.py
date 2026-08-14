# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Discussion Engine Package."""

from .session import DiscussionEngine, DiscussionSession, DiscussionResult, DiscussionStatus
from .proposal import ProposalPhase, Proposal
from .challenge import ChallengePhase, Challenge
from .review_phase import ReviewPhase, ReviewSummary, ArgumentEvaluation
from .decision import DecisionPhase, DecisionResult, Decision
from .escalation import EscalationHandler, EscalationResult
from .conflict import ConflictResolver, Conflict, Resolution

__all__ = [
    "DiscussionEngine",
    "DiscussionSession",
    "DiscussionResult",
    "DiscussionStatus",
    "ProposalPhase",
    "Proposal",
    "ChallengePhase",
    "Challenge",
    "ReviewPhase",
    "ReviewSummary",
    "ArgumentEvaluation",
    "DecisionPhase",
    "DecisionResult",
    "Decision",
    "EscalationHandler",
    "EscalationResult",
    "ConflictResolver",
    "Conflict",
    "Resolution"
]
