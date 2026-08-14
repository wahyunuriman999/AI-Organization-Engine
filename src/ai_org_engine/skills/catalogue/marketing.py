</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

MARKETING_SKILLS = [
    SkillDefinition(
        id='skill.marketing.seo', name='SEO', category='marketing.digital',
        description='Search Engine Optimization for organic growth.',
        capabilities_provided=['keyword_research', 'on_page_seo'], prerequisite_skills=[], common_roles=['SEO_Specialist', 'Marketing_Director'], domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.content_strategy', name='Content Strategy', category='marketing.content',
        description='Planning and executing content marketing strategies.',
        capabilities_provided=['content_planning', 'editorial_calendar'], prerequisite_skills=[], common_roles=['Content_Strategist', 'Marketing_Director'], domain='marketing'
    ),
]\n