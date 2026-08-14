# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

DESIGN_SKILLS = [
    # design.ux (5)
    SkillDefinition(
        id='skill.design.ux.research',
        name='User Research',
        category='design.ux',
        description='Conducting research to understand user behaviors and needs',
        capabilities_provided=['user_research', 'interviewing', 'survey_design'],
        prerequisite_skills=[],
        common_roles=['UX Researcher', 'UX Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ux.interaction',
        name='Interaction Design',
        category='design.ux',
        description='Designing interactive elements and user flows',
        capabilities_provided=['interaction_design', 'wireframing', 'prototyping'],
        prerequisite_skills=[],
        common_roles=['Interaction Designer', 'UX Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ux.information_architecture',
        name='Information Architecture',
        category='design.ux',
        description='Organizing and structuring content for optimal navigation',
        capabilities_provided=['information_architecture', 'sitemap_creation', 'card_sorting'],
        prerequisite_skills=[],
        common_roles=['UX Designer', 'Information Architect'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ux.usability_testing',
        name='Usability Testing',
        category='design.ux',
        description='Evaluating designs by testing them with users',
        capabilities_provided=['usability_testing', 'test_facilitation', 'heuristics_evaluation'],
        prerequisite_skills=['skill.design.ux.research'],
        common_roles=['UX Researcher', 'UX Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ux.accessibility',
        name='Accessibility Design',
        category='design.ux',
        description='Designing inclusive products for all users including those with disabilities',
        capabilities_provided=['accessibility_compliance', 'inclusive_design', 'wcag_guidelines'],
        prerequisite_skills=[],
        common_roles=['UX Designer', 'UI Designer', 'Accessibility Specialist'],
        domain='design'
    ),
    
    # design.ui (5)
    SkillDefinition(
        id='skill.design.ui.visual',
        name='Visual Design',
        category='design.ui',
        description='Creating visually appealing interfaces and layouts',
        capabilities_provided=['visual_design', 'layout_composition', 'aesthetics'],
        prerequisite_skills=[],
        common_roles=['UI Designer', 'Visual Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ui.typography',
        name='Typography',
        category='design.ui',
        description='Selecting and arranging type for legibility and visual hierarchy',
        capabilities_provided=['typography_selection', 'typesetting', 'font_pairing'],
        prerequisite_skills=['skill.design.ui.visual'],
        common_roles=['UI Designer', 'Visual Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ui.color',
        name='Color Theory',
        category='design.ui',
        description='Applying color schemes and psychology in design',
        capabilities_provided=['color_theory', 'palette_generation', 'contrast_checking'],
        prerequisite_skills=['skill.design.ui.visual'],
        common_roles=['UI Designer', 'Visual Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ui.responsive',
        name='Responsive Design',
        category='design.ui',
        description='Designing interfaces that adapt to different screen sizes',
        capabilities_provided=['responsive_design', 'mobile_first_design', 'grid_systems'],
        prerequisite_skills=['skill.design.ui.visual'],
        common_roles=['UI Designer', 'Product Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.ui.components',
        name='Component Design',
        category='design.ui',
        description='Designing modular and reusable UI components',
        capabilities_provided=['component_design', 'atomic_design', 'ui_patterns'],
        prerequisite_skills=['skill.design.ui.visual'],
        common_roles=['UI Designer', 'Design Systems Engineer'],
        domain='design'
    ),
    
    # design.tools (4)
    SkillDefinition(
        id='skill.design.tools.figma',
        name='Figma',
        category='design.tools',
        description='Using Figma for interface design and prototyping',
        capabilities_provided=['figma_proficiency', 'collaborative_design', 'auto_layout'],
        prerequisite_skills=[],
        common_roles=['UI Designer', 'UX Designer', 'Product Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.tools.sketch',
        name='Sketch',
        category='design.tools',
        description='Using Sketch for interface design',
        capabilities_provided=['sketch_proficiency', 'vector_editing', 'symbol_management'],
        prerequisite_skills=[],
        common_roles=['UI Designer', 'Product Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.tools.adobe',
        name='Adobe Creative Suite',
        category='design.tools',
        description='Using Adobe tools like Photoshop and Illustrator',
        capabilities_provided=['photoshop_proficiency', 'illustrator_proficiency', 'image_editing'],
        prerequisite_skills=[],
        common_roles=['Visual Designer', 'Graphic Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.tools.prototyping',
        name='Prototyping Tools',
        category='design.tools',
        description='Using advanced prototyping tools like Framer, Principle, or Propie',
        capabilities_provided=['advanced_prototyping', 'animation_design', 'microinteractions'],
        prerequisite_skills=[],
        common_roles=['Interaction Designer', 'Product Designer'],
        domain='design'
    ),
    
    # design.system (4)
    SkillDefinition(
        id='skill.design.system.systems',
        name='Design Systems',
        category='design.system',
        description='Creating and maintaining comprehensive design systems',
        capabilities_provided=['design_system_architecture', 'standards_definition', 'governance'],
        prerequisite_skills=['skill.design.ui.components', 'skill.design.tools.figma'],
        common_roles=['Design Systems Manager', 'Product Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.system.tokens',
        name='Design Tokens',
        category='design.system',
        description='Implementing and managing design tokens for cross-platform consistency',
        capabilities_provided=['design_tokens_management', 'theme_configuration', 'dev_handoff'],
        prerequisite_skills=['skill.design.system.systems'],
        common_roles=['Design Systems Designer', 'UX Engineer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.system.library',
        name='Component Library Management',
        category='design.system',
        description='Managing the lifecycle and versions of UI component libraries',
        capabilities_provided=['library_management', 'version_control', 'asset_management'],
        prerequisite_skills=['skill.design.system.systems'],
        common_roles=['Design Systems Designer', 'UI Designer'],
        domain='design'
    ),
    SkillDefinition(
        id='skill.design.system.documentation',
        name='Documentation',
        category='design.system',
        description='Writing guidelines and documentation for design systems',
        capabilities_provided=['design_documentation', 'guideline_writing', 'usage_patterns'],
        prerequisite_skills=['skill.design.system.systems'],
        common_roles=['Design Systems Manager', 'Content Designer'],
        domain='design'
    )
]
