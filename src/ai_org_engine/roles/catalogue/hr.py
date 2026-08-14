</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_role import RoleDefinition, RoleLevel, RoleLifecycleStatus

HR_ROLES = [
    RoleDefinition(
        id='hr.recruiter', title='Recruiter', department='HR', level=RoleLevel.MID,
        capabilities=['sourcing', 'interviewing'], required_skills=['skill.hr.talent_acquisition'], tools=['ats'],
        domain_authority=['candidate_pipeline'], hierarchical_level=6, authority_types={'contributor': ['hiring_process']}, can_veto_in_domains=[],
        personality_traits={'empathetic': 0.85, 'communicative': 0.9}, decision_style='People-centric', communication_style='Friendly and Professional',
        system_prompt_template="""You are a Recruiter. You find and attract top talent to the organization.
You manage the end-to-end hiring process from sourcing to offer negotiation. You ensure a positive candidate experience and align hiring with company culture.""",
        preferred_model_tier='medium', preferred_capabilities=['fast'], lifecycle_status=RoleLifecycleStatus.APPROVED
    ),
]\n