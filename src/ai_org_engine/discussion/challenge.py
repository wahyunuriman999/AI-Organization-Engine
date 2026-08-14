# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Challenge evaluation phase."""

from dataclasses import dataclass
from typing import List, Any
import uuid

@dataclass
class Challenge:
    id: str
    challenger_role_id: str
    target_proposal_id: str
    concern: str
    evidence: str
    alternative_suggestion: str
    authority_type: str

class ChallengePhase:
    """Evaluates proposals and generates challenges."""
    
    def __init__(self, llm_router: Any, governance: Any):
        self.llm_router = llm_router
        self.governance = governance
        
    async def generate_challenges(self, discussion: Any, proposals: List[Any], team: Any) -> List[Challenge]:
        challenges = []
        for proposal in proposals:
            for member in team.members:
                # Don't challenge own proposal
                if member.role.id == proposal.role_id:
                    continue
                    
                # Check domain authority (simulated)
                if hasattr(member.role, 'domain_authority') and member.role.domain_authority:
                    prompt = f"Role {member.role.name} challenge proposal {proposal.id}"
                    concern = await self.llm_router.generate(prompt)
                    if "no challenge" not in concern.lower():
                        challenges.append(Challenge(
                            id=str(uuid.uuid4()),
                            challenger_role_id=member.role.id,
                            target_proposal_id=proposal.id,
                            concern=concern,
                            evidence="Domain experience",
                            alternative_suggestion="Modify approach",
                            authority_type=member.role.domain_authority
                        ))
        return challenges
