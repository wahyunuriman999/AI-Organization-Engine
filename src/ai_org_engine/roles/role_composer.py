# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Set, Any
import uuid
import hashlib
from .base_role import RoleDefinition, RoleLevel, RoleLifecycleStatus

@dataclass
class CompositionResult:
    """Deterministic output contract for role composition."""
    role: RoleDefinition
    source_skills: List[str]
    covered_capabilities: List[str]
    uncovered_capabilities: List[str]
    authority_assigned: Dict[str, List[str]]
    seniority_rationale: str
    reporting_suggestion: Optional[str]
    composition_method: str  # 'from_skills', 'from_roles', 'from_gap'
    validation_passed: bool
    validation_errors: List[str]

class RoleComposer:
    def __init__(self, skill_registry=None, role_registry=None):
        self.skill_registry = skill_registry
        self.role_registry = role_registry
    
    def compose_from_skills(self, required_skills: List[str], context: Dict[str, Any] = None) -> CompositionResult:
        """Compose a new role from a set of required skills.
        
        Flow:
        1. Look up each skill in skill_registry
        2. Aggregate capabilities_provided from all skills
        3. Determine department from most common skill domain
        4. Determine seniority from skill complexity/count
        5. Construct a real system prompt from the skills
        6. Generate unique ID from skill fingerprint
        7. Assign authority types based on domain
        8. Validate the composed role
        """
        # Implementation:
        found_skills = []
        missing_skills = []
        for skill_id in required_skills:
            if self.skill_registry:
                skill = self.skill_registry.get_by_id(skill_id)
                if skill:
                    found_skills.append(skill)
                else:
                    missing_skills.append(skill_id)
            else:
                missing_skills.append(skill_id)
        
        # Aggregate capabilities
        all_caps = []
        for s in found_skills:
            all_caps.extend(s.capabilities_provided)
        unique_caps = list(dict.fromkeys(all_caps))  # preserve order, dedupe
        
        # Determine department from dominant domain
        domain_counts = {}
        for s in found_skills:
            domain_counts[s.domain] = domain_counts.get(s.domain, 0) + 1
        department = max(domain_counts, key=domain_counts.get) if domain_counts else 'Cross-functional'
        department = department.title()
        
        # Determine seniority
        skill_count = len(found_skills)
        if skill_count >= 8:
            level = RoleLevel.SENIOR
            h_level = 5
            seniority_rationale = f"Senior level: requires {skill_count} diverse skills"
        elif skill_count >= 4:
            level = RoleLevel.MID
            h_level = 6
            seniority_rationale = f"Mid level: requires {skill_count} skills"
        else:
            level = RoleLevel.JUNIOR
            h_level = 7
            seniority_rationale = f"Junior level: {skill_count} skills required"
        
        # Generate deterministic ID
        skill_fingerprint = hashlib.md5('|'.join(sorted(required_skills)).encode()).hexdigest()[:8]
        role_id = f"composed.{department.lower()}.{skill_fingerprint}"
        
        # Build real system prompt
        skill_names = [s.name for s in found_skills]
        title = f"{department} Specialist" if skill_count <= 4 else f"Senior {department} Specialist"
        if context and 'title_hint' in context:
            title = context['title_hint']
        
        system_prompt = f"""You are a {title} with expertise in: {', '.join(skill_names)}.
Your primary capabilities are: {', '.join(unique_caps[:5])}.
You apply your skills to deliver high-quality work in the {department} domain.
When collaborating, you bring deep knowledge of {', '.join(skill_names[:3])} to discussions.
You challenge proposals outside your competency but defer to domain experts.
You are accountable for deliverables within your skill set."""
        
        # Assign authority
        authority_types = {'domain': [department.lower()]}
        if level in [RoleLevel.SENIOR, RoleLevel.MANAGER]:
            authority_types['approval'] = [department.lower()]
        
        # Determine reporting
        reporting = None
        if self.role_registry:
            # Find a manager in the same department
            dept_roles = self.role_registry.find_by_department(department.lower())
            managers = [r for r in dept_roles if r.level in [RoleLevel.MANAGER, RoleLevel.DIRECTOR]]
            if managers:
                reporting = managers[0].id
        
        role = RoleDefinition(
            id=role_id,
            title=title,
            department=department,
            level=level,
            capabilities=unique_caps,
            required_skills=required_skills,
            tools=[],
            domain_authority=[department.lower()],
            hierarchical_level=h_level,
            authority_types=authority_types,
            can_veto_in_domains=[],
            personality_traits={'analytical': 0.8, 'collaborative': 0.7},
            decision_style='Domain-driven',
            communication_style='Technical and Clear',
            system_prompt_template=system_prompt,
            preferred_model_tier='medium' if level == RoleLevel.MID else 'high',
            preferred_capabilities=['reasoning'],
            lifecycle_status=RoleLifecycleStatus.PROPOSED,
            is_generated=True,
            reports_to=reporting
        )
        
        # Validate
        errors = self._validate_role(role)
        
        return CompositionResult(
            role=role,
            source_skills=required_skills,
            covered_capabilities=unique_caps,
            uncovered_capabilities=missing_skills,
            authority_assigned=authority_types,
            seniority_rationale=seniority_rationale,
            reporting_suggestion=reporting,
            composition_method='from_skills',
            validation_passed=len(errors) == 0,
            validation_errors=errors
        )
    
    def compose_from_roles(self, role_ids: List[str]) -> CompositionResult:
        """Merge multiple roles into one composite role.
        
        Flow:
        1. Look up each role in role_registry
        2. Union all capabilities
        3. Union all required_skills
        4. Take highest seniority level
        5. Merge authority types
        6. Build merged system prompt
        7. Generate unique ID
        """
        found_roles = []
        for rid in role_ids:
            if self.role_registry:
                role = self.role_registry.get_by_id(rid)
                if role:
                    found_roles.append(role)
        
        if not found_roles:
            return CompositionResult(
                role=None, source_skills=[], covered_capabilities=[], uncovered_capabilities=[],
                authority_assigned={}, seniority_rationale='No roles found',
                reporting_suggestion=None, composition_method='from_roles',
                validation_passed=False, validation_errors=['No valid source roles found']
            )
        
        # Union capabilities and skills
        all_caps = []
        all_skills = []
        all_domains = set()
        all_authority = {}
        all_veto = []
        
        for r in found_roles:
            all_caps.extend(r.capabilities)
            all_skills.extend(r.required_skills)
            all_domains.update(r.domain_authority)
            for k, v in r.authority_types.items():
                if k not in all_authority:
                    all_authority[k] = []
                all_authority[k].extend(v)
            all_veto.extend(r.can_veto_in_domains)
        
        unique_caps = list(dict.fromkeys(all_caps))
        unique_skills = list(dict.fromkeys(all_skills))
        
        # Highest seniority
        best_level = min(found_roles, key=lambda r: r.hierarchical_level)
        
        # Generate ID
        fingerprint = hashlib.md5('|'.join(sorted(role_ids)).encode()).hexdigest()[:8]
        merged_dept = found_roles[0].department
        role_id = f"merged.{merged_dept.lower()}.{fingerprint}"
        
        titles = [r.title for r in found_roles]
        title = f"Merged: {' + '.join(titles[:2])}"
        if len(titles) > 2:
            title += f" (+{len(titles)-2} more)"
        
        prompts = [r.system_prompt_template for r in found_roles]
        system_prompt = f"""You are a composite role merging the responsibilities of: {', '.join(titles)}.
Your combined capabilities include: {', '.join(unique_caps[:8])}.
You balance multiple domain perspectives and can contribute across: {', '.join(list(all_domains)[:4])}.
When making decisions, consider all domains you represent. Escalate conflicts to your reporting manager."""
        
        role = RoleDefinition(
            id=role_id, title=title, department=merged_dept,
            level=best_level.level, capabilities=unique_caps, required_skills=unique_skills,
            tools=[], domain_authority=list(all_domains), hierarchical_level=best_level.hierarchical_level,
            authority_types=all_authority, can_veto_in_domains=list(set(all_veto)),
            personality_traits={'versatile': 0.9, 'collaborative': 0.8},
            decision_style='Multi-domain', communication_style='Adaptive',
            system_prompt_template=system_prompt,
            preferred_model_tier='high', preferred_capabilities=['reasoning'],
            lifecycle_status=RoleLifecycleStatus.PROPOSED, is_generated=True,
            reports_to=found_roles[0].reports_to
        )
        
        errors = self._validate_role(role)
        return CompositionResult(
            role=role, source_skills=unique_skills, covered_capabilities=unique_caps,
            uncovered_capabilities=[], authority_assigned=all_authority,
            seniority_rationale=f"Inherited from highest-level source: {best_level.title}",
            reporting_suggestion=found_roles[0].reports_to,
            composition_method='from_roles', validation_passed=len(errors)==0,
            validation_errors=errors
        )
    
    def generate_role_from_gap(self, capability_gap: List[str], context: Dict[str, Any] = None) -> CompositionResult:
        """Generate a new role to fill specific capability gaps.
        
        Flow:
        1. Find skills that provide the missing capabilities
        2. Determine what domain these capabilities belong to
        3. Check if existing roles partially cover the gap
        4. Construct a specialized role for the gap
        5. Assign appropriate authority
        6. Set lifecycle to PROPOSED (never auto-approve)
        """
        matching_skills = []
        covered_by_skills = []
        still_uncovered = list(capability_gap)
        
        if self.skill_registry:
            for cap in capability_gap:
                skills = self.skill_registry.find_by_capability(cap)
                for s in skills:
                    if s.id not in [ms.id for ms in matching_skills]:
                        matching_skills.append(s)
                    if cap in still_uncovered:
                        still_uncovered.remove(cap)
                        covered_by_skills.append(cap)
        
        # Determine domain
        domain_counts = {}
        for s in matching_skills:
            domain_counts[s.domain] = domain_counts.get(s.domain, 0) + 1
        department = max(domain_counts, key=domain_counts.get).title() if domain_counts else 'Cross-functional'
        
        # Build role
        skill_ids = [s.id for s in matching_skills]
        fingerprint = hashlib.md5('|'.join(sorted(capability_gap)).encode()).hexdigest()[:8]
        role_id = f"proposed.{department.lower()}.gap_{fingerprint}"
        
        cap_names = ', '.join(capability_gap[:5])
        title = f"{department} Gap Specialist" if len(capability_gap) <= 3 else f"Senior {department} Specialist"
        
        system_prompt = f"""You were proposed to fill a capability gap in: {cap_names}.
Your role exists because the current team lacks coverage in these areas.
You bring specialized knowledge from: {', '.join([s.name for s in matching_skills[:5]])}.
You must validate your approach with the team lead before making autonomous decisions.
Your lifecycle status is PROPOSED — you require validation and approval before becoming ACTIVE."""
        
        skill_count = len(matching_skills)
        level = RoleLevel.SENIOR if skill_count >= 5 else RoleLevel.MID
        h_level = 5 if level == RoleLevel.SENIOR else 6
        
        authority_types = {'domain': [department.lower()]}
        
        role = RoleDefinition(
            id=role_id, title=title, department=department,
            level=level, capabilities=capability_gap, required_skills=skill_ids,
            tools=[], domain_authority=[department.lower()], hierarchical_level=h_level,
            authority_types=authority_types, can_veto_in_domains=[],
            personality_traits={'specialist': 0.9, 'methodical': 0.8},
            decision_style='Evidence-based', communication_style='Precise',
            system_prompt_template=system_prompt,
            preferred_model_tier='high', preferred_capabilities=['reasoning'],
            lifecycle_status=RoleLifecycleStatus.PROPOSED, is_generated=True
        )
        
        errors = self._validate_role(role)
        return CompositionResult(
            role=role, source_skills=skill_ids, covered_capabilities=covered_by_skills,
            uncovered_capabilities=still_uncovered, authority_assigned=authority_types,
            seniority_rationale=f"Level based on {skill_count} matching skills",
            reporting_suggestion=None, composition_method='from_gap',
            validation_passed=len(errors)==0, validation_errors=errors
        )
    
    def _validate_role(self, role: RoleDefinition) -> List[str]:
        """Validate a composed role meets minimum standards."""
        errors = []
        if not role.capabilities or len(role.capabilities) < 1:
            errors.append('Role must have at least 1 capability')
        if not role.system_prompt_template or len(role.system_prompt_template) < 50:
            errors.append('System prompt must be at least 50 characters')
        if not role.id or role.id in ['composed_role_skills', 'composed_role_merge', 'proposed_gap_filler']:
            errors.append('Role must have a unique, non-placeholder ID')
        if role.department == 'TBD':
            errors.append('Department must be determined, not TBD')
        return errors
