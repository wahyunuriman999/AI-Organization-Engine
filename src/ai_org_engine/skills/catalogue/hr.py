</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

HR_SKILLS = [
    SkillDefinition(
        id='skill.hr.talent_acquisition', name='Talent Acquisition', category='hr.recruiting',
        description='Sourcing, interviewing, and hiring talent.',
        capabilities_provided=['sourcing', 'interviewing'], prerequisite_skills=[], common_roles=['Recruiter', 'HR_Director'], domain='hr'
    ),
    SkillDefinition(
        id='skill.hr.employee_relations', name='Employee Relations', category='hr.management',
        description='Managing workplace relationships and conflict resolution.',
        capabilities_provided=['conflict_resolution', 'performance_management'], prerequisite_skills=[], common_roles=['HR_Business_Partner', 'HR_Director'], domain='hr'
    ),
]\n