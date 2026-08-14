# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

HR_SKILLS = [
    SkillDefinition(
        id='skill.hr.talent.recruitment',
        name='Recruitment',
        category='hr.talent',
        description='Sourcing, interviewing, and hiring candidates',
        capabilities_provided=['recruitment_sourcing', 'interviewing'],
        prerequisite_skills=[],
        common_roles=['Recruiter', 'Talent Acquisition Manager'],
        domain='hr'
    ),
    SkillDefinition(
        id='skill.hr.talent.assessment',
        name='Talent Assessment',
        category='hr.talent',
        description='Evaluating candidate skills and cultural fit',
        capabilities_provided=['candidate_assessment', 'skill_evaluation'],
        prerequisite_skills=['skill.hr.talent.recruitment'],
        common_roles=['Recruiter', 'HR Business Partner'],
        domain='hr'
    ),
    SkillDefinition(
        id='skill.hr.talent.employer_brand',
        name='Employer Branding',
        category='hr.talent',
        description='Managing and promoting the employer brand',
        capabilities_provided=['employer_branding', 'recruitment_marketing'],
        prerequisite_skills=[],
        common_roles=['Employer Brand Manager', 'Talent Acquisition Manager'],
        domain='hr'
    ),
    SkillDefinition(
        id='skill.hr.development.training',
        name='Training Design',
        category='hr.development',
        description='Designing and implementing employee training programs',
        capabilities_provided=['training_design', 'instructional_design'],
        prerequisite_skills=[],
        common_roles=['L&D Specialist', 'HR Manager'],
        domain='hr'
    ),
    SkillDefinition(
        id='skill.hr.development.performance',
        name='Performance Management',
        category='hr.development',
        description='Managing employee performance evaluation processes',
        capabilities_provided=['performance_management', 'feedback_coaching'],
        prerequisite_skills=[],
        common_roles=['HR Business Partner', 'HR Manager'],
        domain='hr'
    ),
    SkillDefinition(
        id='skill.hr.development.od',
        name='Organizational Development',
        category='hr.development',
        description='Improving organizational effectiveness and health',
        capabilities_provided=['organizational_development', 'change_management'],
        prerequisite_skills=['skill.hr.development.performance'],
        common_roles=['OD Consultant', 'VP of HR'],
        domain='hr'
    )
]
