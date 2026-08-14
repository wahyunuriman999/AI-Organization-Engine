</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

FINANCE_SKILLS = [
    SkillDefinition(
        id='skill.finance.financial_analysis', name='Financial Analysis', category='finance.analysis',
        description='Analyzing financial statements and market trends.',
        capabilities_provided=['financial_modeling', 'variance_analysis'], prerequisite_skills=[], common_roles=['Financial_Analyst', 'CFO'], domain='finance'
    ),
    SkillDefinition(
        id='skill.finance.budgeting_forecasting', name='Budgeting & Forecasting', category='finance.planning',
        description='Creating budgets and financial forecasts.',
        capabilities_provided=['budget_creation', 'forecasting'], prerequisite_skills=['skill.finance.financial_analysis'], common_roles=['Budget_Controller', 'CFO'], domain='finance'
    ),
]\n