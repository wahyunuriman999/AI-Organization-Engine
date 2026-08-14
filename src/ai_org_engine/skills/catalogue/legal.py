</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

LEGAL_SKILLS = [
    SkillDefinition(
        id='skill.legal.contract_law', name='Contract Law', category='legal.corporate',
        description='Drafting and reviewing corporate contracts.',
        capabilities_provided=['contract_drafting', 'negotiation'], prerequisite_skills=[], common_roles=['Contract_Manager', 'General_Counsel'], domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.data_privacy_gdpr', name='Data Privacy (GDPR)', category='legal.compliance',
        description='Knowledge of GDPR and data protection laws.',
        capabilities_provided=['privacy_compliance', 'data_auditing'], prerequisite_skills=[], common_roles=['Privacy_Officer', 'Compliance_Officer'], domain='legal'
    ),
]\n