</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

DESIGN_SKILLS = [
    SkillDefinition(
        id='skill.design.ui_design', name='UI Design', category='design.ui',
        description='User Interface Design principles and practices.',
        capabilities_provided=['interface_creation', 'visual_layout'], prerequisite_skills=[], common_roles=['UI_Designer', 'Product_Designer'], domain='design'
    ),
    SkillDefinition(
        id='skill.design.ux_design', name='UX Design', category='design.ux',
        description='User Experience Design, wireframing, and user journeys.',
        capabilities_provided=['user_journey_mapping', 'wireframing'], prerequisite_skills=[], common_roles=['UX_Designer', 'Product_Designer'], domain='design'
    ),
    SkillDefinition(
        id='skill.design.tools.figma', name='Figma', category='design.tools',
        description='Proficiency in Figma for collaborative design.',
        capabilities_provided=['prototyping', 'collaborative_design'], prerequisite_skills=['skill.design.ui_design'], common_roles=['UI_Designer', 'UX_Designer'], domain='design'
    ),
]\n