</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List
from .base_role import RoleDefinition, RoleLevel, RoleLifecycleStatus

class RoleComposer:
    """Composes new roles dynamically."""
    
    def compose_from_skills(self, required_skills: List[str], skill_registry) -> RoleDefinition:
        return RoleDefinition(
            id="composed_role_skills",
            title="Generated Role",
            department="TBD",
            level=RoleLevel.MID,
            capabilities=[],
            required_skills=required_skills,
            tools=[],
            domain_authority=[],
            hierarchical_level=5,
            authority_types={},
            can_veto_in_domains=[],
            personality_traits={},
            decision_style="Collaborative",
            communication_style="Direct",
            system_prompt_template="You are a dynamically composed role. Fulfill your assigned duties.",
            preferred_model_tier="medium",
            preferred_capabilities=[],
            lifecycle_status=RoleLifecycleStatus.DRAFT,
            is_generated=True
        )

    def compose_from_roles(self, role_ids: List[str], role_registry) -> RoleDefinition:
        return RoleDefinition(
            id="composed_role_merge",
            title="Merged Role",
            department="TBD",
            level=RoleLevel.MANAGER,
            capabilities=[],
            required_skills=[],
            tools=[],
            domain_authority=[],
            hierarchical_level=4,
            authority_types={},
            can_veto_in_domains=[],
            personality_traits={},
            decision_style="Collaborative",
            communication_style="Direct",
            system_prompt_template="You are a merged role. Balance your responsibilities.",
            preferred_model_tier="high",
            preferred_capabilities=[],
            lifecycle_status=RoleLifecycleStatus.DRAFT,
            is_generated=True
        )

    def generate_role_from_gap(self, capability_gap: List[str], skill_registry, existing_roles) -> RoleDefinition:
        return RoleDefinition(
            id="proposed_gap_filler",
            title="Gap Filler Role",
            department="Cross-functional",
            level=RoleLevel.SENIOR,
            capabilities=capability_gap,
            required_skills=[],
            tools=[],
            domain_authority=[],
            hierarchical_level=5,
            authority_types={},
            can_veto_in_domains=[],
            personality_traits={},
            decision_style="Independent",
            communication_style="Analytical",
            system_prompt_template="You are proposed to fill a critical gap. Address the missing capabilities efficiently.",
            preferred_model_tier="high",
            preferred_capabilities=[],
            lifecycle_status=RoleLifecycleStatus.PROPOSED,
            is_generated=True
        )\n