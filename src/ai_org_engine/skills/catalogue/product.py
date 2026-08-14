# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

PRODUCT_SKILLS = [
    SkillDefinition(
        id='skill.product.management.strategy',
        name='Product Strategy',
        category='product.management',
        description='Developing product vision and strategy',
        capabilities_provided=['product_strategy', 'vision_planning'],
        prerequisite_skills=[],
        common_roles=['Product Manager', 'Director of Product'],
        domain='product'
    ),
    SkillDefinition(
        id='skill.product.management.roadmap',
        name='Roadmap Planning',
        category='product.management',
        description='Planning and maintaining product roadmaps',
        capabilities_provided=['roadmap_planning', 'feature_prioritization'],
        prerequisite_skills=['skill.product.management.strategy'],
        common_roles=['Product Manager'],
        domain='product'
    ),
    SkillDefinition(
        id='skill.product.management.stakeholder',
        name='Stakeholder Management',
        category='product.management',
        description='Managing communication with internal and external stakeholders',
        capabilities_provided=['stakeholder_management', 'communication'],
        prerequisite_skills=[],
        common_roles=['Product Manager', 'VP of Product'],
        domain='product'
    ),
    SkillDefinition(
        id='skill.product.management.competitive_analysis',
        name='Competitive Analysis',
        category='product.management',
        description='Analyzing competitors and market trends',
        capabilities_provided=['competitive_analysis', 'market_research'],
        prerequisite_skills=[],
        common_roles=['Product Manager', 'Product Marketing Manager'],
        domain='product'
    ),
    SkillDefinition(
        id='skill.product.analytics.core',
        name='Product Analytics',
        category='product.analytics',
        description='Analyzing product usage and performance data',
        capabilities_provided=['product_analytics', 'data_interpretation'],
        prerequisite_skills=[],
        common_roles=['Data Analyst', 'Product Manager'],
        domain='product'
    ),
    SkillDefinition(
        id='skill.product.analytics.ab_testing',
        name='A/B Testing',
        category='product.analytics',
        description='Designing and analyzing A/B tests',
        capabilities_provided=['ab_testing', 'experimentation'],
        prerequisite_skills=['skill.product.analytics.core'],
        common_roles=['Product Manager', 'Growth Analyst'],
        domain='product'
    ),
    SkillDefinition(
        id='skill.product.analytics.metrics',
        name='User Metrics',
        category='product.analytics',
        description='Defining and tracking key user metrics',
        capabilities_provided=['metric_definition', 'kpi_tracking'],
        prerequisite_skills=['skill.product.analytics.core'],
        common_roles=['Product Manager', 'Data Analyst'],
        domain='product'
    ),
    SkillDefinition(
        id='skill.product.analytics.market_research',
        name='Market Research',
        category='product.analytics',
        description='Conducting primary and secondary market research',
        capabilities_provided=['market_research', 'user_interviews'],
        prerequisite_skills=[],
        common_roles=['Product Manager', 'UX Researcher'],
        domain='product'
    )
]
