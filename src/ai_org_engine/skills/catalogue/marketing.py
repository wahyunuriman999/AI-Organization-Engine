# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

MARKETING_SKILLS = [
    SkillDefinition(
        id='skill.marketing.digital.seo',
        name='SEO',
        category='marketing.digital',
        description='Search Engine Optimization strategies and execution',
        capabilities_provided=['seo_optimization', 'keyword_research'],
        prerequisite_skills=[],
        common_roles=['SEO Specialist', 'Digital Marketing Manager'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.digital.sem_ppc',
        name='SEM/PPC',
        category='marketing.digital',
        description='Search Engine Marketing and Pay-Per-Click advertising',
        capabilities_provided=['sem_management', 'ppc_optimization'],
        prerequisite_skills=[],
        common_roles=['Performance Marketer', 'Digital Marketing Manager'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.digital.content',
        name='Content Marketing',
        category='marketing.digital',
        description='Creating and distributing valuable marketing content',
        capabilities_provided=['content_creation', 'content_strategy'],
        prerequisite_skills=[],
        common_roles=['Content Marketer', 'Copywriter'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.digital.email',
        name='Email Marketing',
        category='marketing.digital',
        description='Designing and executing email marketing campaigns',
        capabilities_provided=['email_campaign_management', 'marketing_automation'],
        prerequisite_skills=[],
        common_roles=['Email Marketing Specialist', 'Digital Marketing Manager'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.analytics.core',
        name='Marketing Analytics',
        category='marketing.analytics',
        description='Analyzing marketing campaign performance data',
        capabilities_provided=['marketing_analytics', 'campaign_reporting'],
        prerequisite_skills=[],
        common_roles=['Marketing Analyst', 'Growth Marketer'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.analytics.attribution',
        name='Attribution Modeling',
        category='marketing.analytics',
        description='Modeling multi-touch attribution for marketing channels',
        capabilities_provided=['attribution_modeling', 'roi_analysis'],
        prerequisite_skills=['skill.marketing.analytics.core'],
        common_roles=['Marketing Analyst', 'Data Scientist'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.analytics.conversion',
        name='Conversion Optimization',
        category='marketing.analytics',
        description='Optimizing conversion rates for marketing funnels',
        capabilities_provided=['cro_optimization', 'funnel_analysis'],
        prerequisite_skills=['skill.marketing.analytics.core'],
        common_roles=['Growth Marketer', 'Digital Marketing Manager'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.brand.strategy',
        name='Brand Strategy',
        category='marketing.brand',
        description='Developing and maintaining brand identity and positioning',
        capabilities_provided=['brand_positioning', 'brand_management'],
        prerequisite_skills=[],
        common_roles=['Brand Manager', 'Marketing Director'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.brand.social',
        name='Social Media Marketing',
        category='marketing.brand',
        description='Managing social media presence and campaigns',
        capabilities_provided=['social_media_management', 'community_engagement'],
        prerequisite_skills=[],
        common_roles=['Social Media Manager', 'Community Manager'],
        domain='marketing'
    ),
    SkillDefinition(
        id='skill.marketing.brand.community',
        name='Community Management',
        category='marketing.brand',
        description='Building and nurturing brand communities',
        capabilities_provided=['community_building', 'moderation'],
        prerequisite_skills=['skill.marketing.brand.social'],
        common_roles=['Community Manager'],
        domain='marketing'
    )
]
