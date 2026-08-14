# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum

class RoleLevel(Enum):
    EXECUTIVE = 1
    DIRECTOR = 2
    MANAGER = 3
    SENIOR = 4
    MID = 5
    JUNIOR = 6

class RoleLifecycleStatus(Enum):
    """Role lifecycle: PROPOSED → DRAFT → VALIDATED → APPROVED → ACTIVE → INACTIVE → DEPRECATED → ARCHIVED"""
    PROPOSED = "PROPOSED"
    DRAFT = "DRAFT"
    VALIDATED = "VALIDATED"
    APPROVED = "APPROVED"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DEPRECATED = "DEPRECATED"
    ARCHIVED = "ARCHIVED"

@dataclass
class RoleDefinition:
    """Definition of a role in the AI Organization."""
    id: str
    title: str
    department: str
    level: RoleLevel
    capabilities: List[str]
    required_skills: List[str]
    tools: List[str]
    domain_authority: List[str]
    hierarchical_level: int
    authority_types: Dict[str, List[str]]
    can_veto_in_domains: List[str]
    personality_traits: Dict[str, float]
    decision_style: str
    communication_style: str
    system_prompt_template: str
    preferred_model_tier: str
    preferred_capabilities: List[str]
    lifecycle_status: RoleLifecycleStatus = RoleLifecycleStatus.APPROVED
    is_generated: bool = False
    parent_role_id: Optional[str] = None
    reports_to: Optional[str] = None
    direct_reports: List[str] = field(default_factory=list)
