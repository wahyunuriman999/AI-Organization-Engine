</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from .base_skill import SkillDefinition
from .skill_registry import SkillRegistry
from .skill_matcher import SkillMatcher
from .skill_taxonomy import SkillTaxonomy

__all__ = ["SkillDefinition", "SkillRegistry", "SkillMatcher", "SkillTaxonomy"]\n