# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

LEGAL_SKILLS = [
    SkillDefinition(
        id='skill.legal.compliance.regulatory',
        name='Regulatory Compliance',
        category='legal.compliance',
        description='Ensuring adherence to industry regulations and laws',
        capabilities_provided=['regulatory_compliance', 'compliance_auditing'],
        prerequisite_skills=[],
        common_roles=['Compliance Officer', 'Legal Counsel'],
        domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.compliance.privacy',
        name='GDPR/Privacy',
        category='legal.compliance',
        description='Managing data privacy and GDPR compliance',
        capabilities_provided=['privacy_compliance', 'data_protection'],
        prerequisite_skills=['skill.legal.compliance.regulatory'],
        common_roles=['Privacy Officer', 'Legal Counsel'],
        domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.compliance.ip',
        name='IP Law',
        category='legal.compliance',
        description='Managing intellectual property rights and patents',
        capabilities_provided=['ip_management', 'patent_filing'],
        prerequisite_skills=[],
        common_roles=['IP Counsel', 'Legal Counsel'],
        domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.compliance.contract_law',
        name='Contract Law',
        category='legal.compliance',
        description='Expertise in contract law and legal agreements',
        capabilities_provided=['contract_law_expertise', 'legal_drafting'],
        prerequisite_skills=[],
        common_roles=['Legal Counsel', 'Contract Specialist'],
        domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.operations.contract_mgmt',
        name='Contract Management',
        category='legal.operations',
        description='Managing the lifecycle of corporate contracts',
        capabilities_provided=['contract_management', 'redlining'],
        prerequisite_skills=['skill.legal.compliance.contract_law'],
        common_roles=['Contract Manager', 'Legal Operations Manager'],
        domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.operations.risk',
        name='Risk Assessment',
        category='legal.operations',
        description='Identifying and assessing legal and corporate risks',
        capabilities_provided=['risk_assessment', 'risk_mitigation'],
        prerequisite_skills=[],
        common_roles=['Risk Manager', 'Legal Counsel'],
        domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.operations.policy',
        name='Policy Development',
        category='legal.operations',
        description='Developing and maintaining corporate policies',
        capabilities_provided=['policy_development', 'policy_enforcement'],
        prerequisite_skills=[],
        common_roles=['Compliance Officer', 'Legal Counsel'],
        domain='legal'
    ),
    SkillDefinition(
        id='skill.legal.operations.license',
        name='License Management',
        category='legal.operations',
        description='Managing software and operational licenses',
        capabilities_provided=['license_management', 'audit_support'],
        prerequisite_skills=[],
        common_roles=['Legal Operations Manager', 'IT Asset Manager'],
        domain='legal'
    )
]
