# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from enum import Enum
from dataclasses import dataclass, field
from typing import List, Optional, Any, Dict


class AuthorityType(Enum):
    ORGANIZATIONAL = 'organizational'
    DOMAIN = 'domain'
    VETO_CONTROL = 'veto_control'
    APPROVAL = 'approval'
    ACCOUNTABILITY = 'accountability'


@dataclass
class AuthorityResolution:
    primary_authority: Any  # The role with primary decision authority
    authority_type: AuthorityType
    secondary: Optional[Any]  # Backup/reviewer
    rationale: str
    domain: str  # The domain this resolution applies to
    veto_holders: List[Any] = field(default_factory=list)  # Who can veto
    requires_approval_from: List[Any] = field(default_factory=list)


@dataclass
class OverrideResult:
    allowed: bool
    requires_governance_review: bool
    rationale: str
    escalation_level: str  # 'none', 'governance', 'human'


@dataclass
class VetoCheckResult:
    has_veto: bool
    veto_domains: List[str]
    rationale: str


class AuthorityEngine:
    """5-Type Authority Model implementation.
    
    Rules:
    1. DOMAIN authority > ORGANIZATIONAL for technical decisions
    2. CEO has ORGANIZATIONAL authority but cannot bypass VETO_CONTROL
    3. Security/Compliance roles have VETO_CONTROL in their domains
    4. APPROVAL authority is required for resource/budget decisions
    5. ACCOUNTABILITY tracks who is responsible for outcomes
    6. Human user is ultimate authority (above CEO)
    """
    
    # Decision types and their primary authority type
    DECISION_AUTHORITY_MAP = {
        'technical': AuthorityType.DOMAIN,
        'architecture': AuthorityType.DOMAIN,
        'design': AuthorityType.DOMAIN,
        'security': AuthorityType.VETO_CONTROL,
        'compliance': AuthorityType.VETO_CONTROL,
        'data_privacy': AuthorityType.VETO_CONTROL,
        'budget': AuthorityType.APPROVAL,
        'resource': AuthorityType.APPROVAL,
        'hiring': AuthorityType.APPROVAL,
        'strategic': AuthorityType.ORGANIZATIONAL,
        'cross_department': AuthorityType.ORGANIZATIONAL,
        'conflict_resolution': AuthorityType.ORGANIZATIONAL,
    }
    
    def resolve_authority(
        self, 
        topic: str, 
        participants: List[Any], 
        decision_type: str,
        domain: str = 'general'
    ) -> AuthorityResolution:
        """Resolve who has authority for a given decision.
        
        Algorithm:
        1. Determine authority type from decision_type
        2. Find participants with that authority type
        3. For DOMAIN: find participant with domain_authority matching the domain
        4. For VETO_CONTROL: find participants with can_veto_in_domains matching
        5. For ORGANIZATIONAL: find highest hierarchical level
        6. For APPROVAL: find participant with approval authority
        """
        if not participants:
            return AuthorityResolution(
                primary_authority=None,
                authority_type=AuthorityType.ORGANIZATIONAL,
                secondary=None,
                rationale='No participants available',
                domain=domain
            )
        
        # Determine required authority type
        required_type = self.DECISION_AUTHORITY_MAP.get(
            decision_type, AuthorityType.ORGANIZATIONAL
        )
        
        primary = None
        secondary = None
        veto_holders = []
        approval_required = []
        rationale_parts = []
        
        # Find veto holders (always check)
        for p in participants:
            if hasattr(p, 'can_veto_in_domains') and p.can_veto_in_domains:
                if domain in p.can_veto_in_domains or 'all' in p.can_veto_in_domains:
                    veto_holders.append(p)
        
        if required_type == AuthorityType.DOMAIN:
            # Domain authority: find the domain expert
            domain_experts = []
            for p in participants:
                if hasattr(p, 'domain_authority'):
                    if domain in p.domain_authority or 'all' in p.domain_authority:
                        domain_experts.append(p)
            
            if domain_experts:
                # Prefer the most senior domain expert
                domain_experts.sort(key=lambda r: r.hierarchical_level)
                primary = domain_experts[0]
                secondary = domain_experts[1] if len(domain_experts) > 1 else None
                rationale_parts.append(
                    f"Domain authority resolved to {primary.title} "
                    f"(domain expert in {domain})"
                )
            else:
                # Fallback to organizational authority
                sorted_by_level = sorted(participants, key=lambda r: r.hierarchical_level)
                primary = sorted_by_level[0]
                rationale_parts.append(
                    f"No domain expert for {domain}; "
                    f"fell back to organizational authority: {primary.title}"
                )
        
        elif required_type == AuthorityType.VETO_CONTROL:
            if veto_holders:
                primary = veto_holders[0]
                rationale_parts.append(
                    f"Veto authority: {primary.title} has veto power in {domain}"
                )
            else:
                sorted_by_level = sorted(participants, key=lambda r: r.hierarchical_level)
                primary = sorted_by_level[0]
                rationale_parts.append(
                    f"No veto holder for {domain}; "
                    f"escalating to {primary.title}"
                )
        
        elif required_type == AuthorityType.APPROVAL:
            approvers = []
            for p in participants:
                if hasattr(p, 'authority_types') and 'approval' in p.authority_types:
                    approvers.append(p)
            
            if approvers:
                approvers.sort(key=lambda r: r.hierarchical_level)
                primary = approvers[0]
                rationale_parts.append(
                    f"Approval authority: {primary.title}"
                )
            else:
                sorted_by_level = sorted(participants, key=lambda r: r.hierarchical_level)
                primary = sorted_by_level[0]
                rationale_parts.append(
                    f"No explicit approver; fell back to {primary.title}"
                )
        
        else:  # ORGANIZATIONAL
            sorted_by_level = sorted(participants, key=lambda r: r.hierarchical_level)
            primary = sorted_by_level[0]
            secondary = sorted_by_level[1] if len(sorted_by_level) > 1 else None
            rationale_parts.append(
                f"Organizational authority: {primary.title} "
                f"(hierarchical level {primary.hierarchical_level})"
            )
        
        if veto_holders:
            veto_names = [v.title for v in veto_holders]
            rationale_parts.append(f"Veto holders: {', '.join(veto_names)}")
        
        return AuthorityResolution(
            primary_authority=primary,
            authority_type=required_type,
            secondary=secondary,
            rationale='. '.join(rationale_parts),
            domain=domain,
            veto_holders=veto_holders,
            requires_approval_from=approval_required
        )
    
    def check_veto_power(self, role: Any, domain: str) -> VetoCheckResult:
        """Check if a role has veto power in a domain."""
        if not hasattr(role, 'can_veto_in_domains'):
            return VetoCheckResult(has_veto=False, veto_domains=[], rationale='Role has no veto configuration')
        
        veto_domains = role.can_veto_in_domains
        has_veto = domain in veto_domains or 'all' in veto_domains
        
        return VetoCheckResult(
            has_veto=has_veto,
            veto_domains=veto_domains,
            rationale=(
                f"{role.title} has veto in {domain}" if has_veto 
                else f"{role.title} does not have veto in {domain} (has: {veto_domains})"
            )
        )
    
    def get_decision_maker(
        self, topic: str, participants: List[Any], 
        decision_type: str = 'general', domain: str = 'general'
    ) -> Any:
        """Convenience: resolve and return just the primary authority."""
        resolution = self.resolve_authority(topic, participants, decision_type, domain)
        return resolution.primary_authority
    
    def can_override(
        self, requester_role: Any, target_role: Any, domain: str
    ) -> OverrideResult:
        """Check if requester can override target's decision.
        
        Rules:
        1. Cannot override VETO_CONTROL without governance review
        2. CEO can override most, but NOT security/compliance veto
        3. Higher hierarchy can override lower (within same domain)
        4. Cross-domain override requires governance review
        """
        # Check if target has veto power
        veto_check = self.check_veto_power(target_role, domain)
        if veto_check.has_veto:
            # Even CEO cannot override veto without governance
            return OverrideResult(
                allowed=False,
                requires_governance_review=True,
                rationale=(
                    f"Cannot override {target_role.title}'s veto power in {domain}. "
                    f"Requires governance review and human escalation."
                ),
                escalation_level='human'
            )
        
        # Check hierarchical override
        req_level = getattr(requester_role, 'hierarchical_level', 99)
        tgt_level = getattr(target_role, 'hierarchical_level', 99)
        
        if req_level < tgt_level:
            # Requester is more senior
            req_domains = set(getattr(requester_role, 'domain_authority', []))
            if domain in req_domains or 'all' in req_domains:
                return OverrideResult(
                    allowed=True,
                    requires_governance_review=False,
                    rationale=(
                        f"{requester_role.title} (level {req_level}) can override "
                        f"{target_role.title} (level {tgt_level}) in {domain}"
                    ),
                    escalation_level='none'
                )
            else:
                return OverrideResult(
                    allowed=False,
                    requires_governance_review=True,
                    rationale=(
                        f"{requester_role.title} is senior but lacks domain authority in {domain}. "
                        f"Cross-domain override requires governance review."
                    ),
                    escalation_level='governance'
                )
        
        # Same or lower level cannot override
        return OverrideResult(
            allowed=False,
            requires_governance_review=True,
            rationale=(
                f"{requester_role.title} (level {req_level}) cannot override "
                f"{target_role.title} (level {tgt_level}). Insufficient authority."
            ),
            escalation_level='governance'
        )
