# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Core domain models for the AI Organization Engine."""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from enum import Enum
import uuid


class ProjectStatus(Enum):
    """Lifecycle status of a project."""
    DRAFT = "DRAFT"
    ANALYZING = "ANALYZING"
    TEAM_FORMING = "TEAM_FORMING"
    DISCUSSING = "DISCUSSING"
    EXECUTING = "EXECUTING"
    REVIEWING = "REVIEWING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


class ProjectComplexity(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class ProjectRiskLevel(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


@dataclass
class Project:
    """A project that the AI Organization Engine will staff and execute."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    objective: str = ""
    description: str = ""
    status: ProjectStatus = ProjectStatus.DRAFT
    complexity: ProjectComplexity = ProjectComplexity.MEDIUM
    risk_level: ProjectRiskLevel = ProjectRiskLevel.MEDIUM
    required_capabilities: List[str] = field(default_factory=list)
    deliverables: List[str] = field(default_factory=list)
    constraints: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_by: Optional[str] = None

    @classmethod
    def create(cls, objective: str, **kwargs) -> "Project":
        """Factory method for creating a project."""
        return cls(objective=objective, **kwargs)


@dataclass
class Task:
    """An atomic unit of work within a project."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    title: str = ""
    description: str = ""
    project_id: str = ""
    assigned_role_id: Optional[str] = None
    required_capabilities: List[str] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    status: str = "PENDING"
    priority: str = "MEDIUM"
    deliverable: str = ""
    result: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Team:
    """A team assembled for a project (P1 concept — pre-Organization domain)."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    project_id: str = ""
    name: str = ""
    roles: List[Any] = field(default_factory=list)
    leader_role_id: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
