# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

FINANCE_SKILLS = [
    SkillDefinition(
        id='skill.finance.analysis.modeling',
        name='Financial Modeling',
        category='finance.analysis',
        description='Building models to represent financial performance',
        capabilities_provided=['financial_modeling', 'scenario_analysis'],
        prerequisite_skills=[],
        common_roles=['Financial Analyst', 'FP&A Manager'],
        domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.analysis.budget',
        name='Budget Analysis',
        category='finance.analysis',
        description='Analyzing and managing departmental budgets',
        capabilities_provided=['budget_management', 'variance_analysis'],
        prerequisite_skills=[],
        common_roles=['Financial Analyst', 'Finance Manager'],
        domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.analysis.revenue',
        name='Revenue Forecasting',
        category='finance.analysis',
        description='Predicting future revenue streams',
        capabilities_provided=['revenue_forecasting', 'pipeline_analysis'],
        prerequisite_skills=['skill.finance.analysis.modeling'],
        common_roles=['FP&A Manager', 'Director of Finance'],
        domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.analysis.cost',
        name='Cost Analysis',
        category='finance.analysis',
        description='Analyzing costs and identifying optimization opportunities',
        capabilities_provided=['cost_analysis', 'efficiency_optimization'],
        prerequisite_skills=[],
        common_roles=['Financial Analyst', 'Controller'],
        domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.operations.procurement',
        name='Procurement',
        category='finance.operations',
        description='Managing the process of acquiring goods and services',
        capabilities_provided=['procurement_management', 'sourcing'],
        prerequisite_skills=[],
        common_roles=['Procurement Manager', 'Finance Operations Manager'],
        domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.operations.vendor',
        name='Vendor Management',
        category='finance.operations',
        description='Managing relationships with third-party vendors',
        capabilities_provided=['vendor_management', 'relationship_management'],
        prerequisite_skills=['skill.finance.operations.procurement'],
        common_roles=['Procurement Manager', 'Vendor Manager'],
        domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.operations.contract',
        name='Contract Negotiation',
        category='finance.operations',
        description='Negotiating financial terms in contracts',
        capabilities_provided=['contract_negotiation', 'term_optimization'],
        prerequisite_skills=[],
        common_roles=['Procurement Manager', 'Director of Finance'],
        domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.operations.reporting',
        name='Financial Reporting',
        category='finance.operations',
        description='Preparing financial statements and reports',
        capabilities_provided=['financial_reporting', 'compliance_reporting'],
        prerequisite_skills=[],
        common_roles=['Controller', 'Accountant'],
        domain='finance'
    )
]
