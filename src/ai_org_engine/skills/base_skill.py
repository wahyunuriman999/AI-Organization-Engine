</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass, field
from typing import List

@dataclass
class SkillDefinition:
    """Definition of a skill within the AI Organization Engine."""
    id: str
    name: str
    category: str
    description: str
    capabilities_provided: List[str]
    prerequisite_skills: List[str]
    common_roles: List[str]
    domain: str
    proficiency_levels: List[str] = field(default_factory=lambda: ["NOVICE", "COMPETENT", "PROFICIENT", "EXPERT"])
    is_certifiable: bool = False
    tags: List[str] = field(default_factory=list)\n