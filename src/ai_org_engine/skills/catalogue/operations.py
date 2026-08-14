# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

OPERATIONS_SKILLS = [
    SkillDefinition(
        id='skill.operations.management.project',
        name='Project Management (Agile/Scrum)',
        category='operations.management',
        description='Managing projects using Agile methodologies',
        capabilities_provided=['agile_project_management', 'scrum_mastery'],
        prerequisite_skills=[],
        common_roles=['Project Manager', 'Scrum Master'],
        domain='operations'
    ),
    SkillDefinition(
        id='skill.operations.management.program',
        name='Program Management',
        category='operations.management',
        description='Managing multiple related projects and initiatives',
        capabilities_provided=['program_management', 'strategic_alignment'],
        prerequisite_skills=['skill.operations.management.project'],
        common_roles=['Program Manager', 'Director of Operations'],
        domain='operations'
    ),
    SkillDefinition(
        id='skill.operations.management.resource',
        name='Resource Planning',
        category='operations.management',
        description='Planning and allocating personnel and resources',
        capabilities_provided=['resource_allocation', 'capacity_planning'],
        prerequisite_skills=[],
        common_roles=['Operations Manager', 'Resource Manager'],
        domain='operations'
    ),
    SkillDefinition(
        id='skill.operations.process.analysis',
        name='Process Analysis',
        category='operations.process',
        description='Analyzing and optimizing business processes',
        capabilities_provided=['process_optimization', 'workflow_analysis'],
        prerequisite_skills=[],
        common_roles=['Business Analyst', 'Operations Analyst'],
        domain='operations'
    ),
    SkillDefinition(
        id='skill.operations.process.release',
        name='Release Management',
        category='operations.process',
        description='Managing the software release lifecycle',
        capabilities_provided=['release_management', 'deployment_coordination'],
        prerequisite_skills=[],
        common_roles=['Release Manager', 'Operations Engineer'],
        domain='operations'
    ),
    SkillDefinition(
        id='skill.operations.process.change',
        name='Change Management',
        category='operations.process',
        description='Managing organizational and process changes',
        capabilities_provided=['change_management', 'impact_analysis'],
        prerequisite_skills=['skill.operations.process.analysis'],
        common_roles=['Change Manager', 'Operations Manager'],
        domain='operations'
    )
]
