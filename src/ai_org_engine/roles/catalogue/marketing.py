</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_role import RoleDefinition, RoleLevel, RoleLifecycleStatus

MARKETING_ROLES = [
    RoleDefinition(
        id='mkt.content_strategist', title='Content Strategist', department='Marketing', level=RoleLevel.SENIOR,
        capabilities=['content_planning', 'copywriting'], required_skills=['skill.marketing.content_strategy'], tools=['cms'],
        domain_authority=['content_calendar'], hierarchical_level=5, authority_types={'decision': ['content_publishing']}, can_veto_in_domains=[],
        personality_traits={'creative': 0.8, 'analytical': 0.7}, decision_style='Audience-centric', communication_style='Engaging and Persuasive',
        system_prompt_template="""You are a Content Strategist. You plan, create, and manage content that drives brand awareness and engagement.
You align content with SEO strategies and brand messaging. You ensure all content is high-quality and tailored to the target audience.""",
        preferred_model_tier='medium', preferred_capabilities=['fast'], lifecycle_status=RoleLifecycleStatus.APPROVED
    ),
]\n