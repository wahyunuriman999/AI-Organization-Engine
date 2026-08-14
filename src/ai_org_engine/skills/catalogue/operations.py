</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

OPERATIONS_SKILLS = [
    SkillDefinition(
        id='skill.ops.process_improvement', name='Process Improvement', category='operations.management',
        description='Identifying and implementing workflow optimizations.',
        capabilities_provided=['process_mapping', 'six_sigma'], prerequisite_skills=[], common_roles=['Process_Improvement_Lead', 'Operations_Manager'], domain='operations'
    ),
    SkillDefinition(
        id='skill.ops.supply_chain_management', name='Supply Chain Management', category='operations.logistics',
        description='Managing end-to-end supply chain operations.',
        capabilities_provided=['inventory_management', 'vendor_negotiation'], prerequisite_skills=[], common_roles=['Supply_Chain_Manager', 'Operations_Manager'], domain='operations'
    ),
]\n