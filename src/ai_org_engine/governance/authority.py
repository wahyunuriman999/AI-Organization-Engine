# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from enum import Enum
from dataclasses import dataclass
from typing import List, Optional, Any

class AuthorityType(Enum):
    ORGANIZATIONAL = 'organizational'
    DOMAIN = 'domain'
    VETO_CONTROL = 'veto_control'
    APPROVAL = 'approval'
    ACCOUNTABILITY = 'accountability'

@dataclass
class AuthorityResolution:
    primary_authority: Any
    authority_type: AuthorityType
    secondary: Optional[Any]
    rationale: str

@dataclass
class OverrideResult:
    allowed: bool
    requires_governance_review: bool
    rationale: str

class AuthorityEngine:
    def resolve_authority(self, topic: str, participants: List[Any], decision_type: str) -> AuthorityResolution:
        if not participants:
            return AuthorityResolution(primary_authority=None, authority_type=AuthorityType.ORGANIZATIONAL, secondary=None, rationale='No participants')
        
        return AuthorityResolution(
            primary_authority=participants[0],
            authority_type=AuthorityType.DOMAIN if decision_type == 'technical' else AuthorityType.ORGANIZATIONAL,
            secondary=participants[1] if len(participants) > 1 else None,
            rationale='Resolved based on decision type rules'
        )
        
    def check_veto_power(self, role: Any, domain: str) -> bool:
        role_type = getattr(role, 'role_type', '')
        return role_type in ['CISO', 'Security', 'Compliance']
        
    def get_decision_maker(self, topic: str, participants: List[Any]) -> Any:
        return participants[0] if participants else None
        
    def can_override(self, requester_role: Any, target_role: Any, domain: str) -> OverrideResult:
        if self.check_veto_power(target_role, domain):
            return OverrideResult(allowed=False, requires_governance_review=True, rationale='Cannot override veto power without governance review')
        return OverrideResult(allowed=True, requires_governance_review=False, rationale='Override permitted')
