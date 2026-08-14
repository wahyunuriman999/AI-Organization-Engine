</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

PRODUCT_SKILLS = [
    SkillDefinition(
        id='skill.product.strategy', name='Product Strategy', category='product.management',
        description='Developing product vision and long-term strategy.',
        capabilities_provided=['strategic_planning', 'vision_setting'], prerequisite_skills=[], common_roles=['Product_Manager', 'Product_Strategist'], domain='product'
    ),
    SkillDefinition(
        id='skill.product.agile_scrum', name='Agile Scrum', category='product.methodology',
        description='Agile development methodologies and Scrum framework.',
        capabilities_provided=['sprint_planning', 'scrum_mastery'], prerequisite_skills=[], common_roles=['Product_Owner', 'Product_Manager'], domain='product'
    ),
]\n