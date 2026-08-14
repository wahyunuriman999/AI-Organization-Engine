</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List
from ..base_skill import SkillDefinition
from .engineering import ENGINEERING_SKILLS
from .design import DESIGN_SKILLS
from .product import PRODUCT_SKILLS
from .marketing import MARKETING_SKILLS
from .finance import FINANCE_SKILLS
from .legal import LEGAL_SKILLS
from .hr import HR_SKILLS
from .operations import OPERATIONS_SKILLS

def get_all_skills() -> List[SkillDefinition]:
    """Aggregate and return all skills from all catalogues."""
    all_skills = []
    all_skills.extend(ENGINEERING_SKILLS)
    all_skills.extend(DESIGN_SKILLS)
    all_skills.extend(PRODUCT_SKILLS)
    all_skills.extend(MARKETING_SKILLS)
    all_skills.extend(FINANCE_SKILLS)
    all_skills.extend(LEGAL_SKILLS)
    all_skills.extend(HR_SKILLS)
    all_skills.extend(OPERATIONS_SKILLS)
    return all_skills\n