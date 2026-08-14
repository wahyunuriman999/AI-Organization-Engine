# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from datetime import datetime
from typing import List, Optional, Any, Dict
from pydantic import BaseModel, ConfigDict, Field

class ProjectCreate(BaseModel):
    objective: str
    complexity: Optional[str] = "medium"
    config: Optional[Dict[str, Any]] = None

class ProjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    objective: str
    status: str
    complexity: str
    risk_level: str
    created_at: datetime
    updated_at: datetime

class RoleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    title: str
    department: str
    level: str
    capabilities: List[str]
    lifecycle_status: str
    hierarchical_level: int

class TeamMemberResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    role_id: str
    role_title: str
    assigned_at: datetime
    status: str

class TeamResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    members: List[TeamMemberResponse]

class DiscussionMessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    role_id: str
    message_type: str
    content: str
    created_at: datetime

class DiscussionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    topic: str
    status: str
    messages: List[DiscussionMessageResponse]

class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    title: str
    description: str
    assigned_to: Optional[str] = None
    status: str
    priority: str

class DecisionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    topic: str
    decision_text: str
    rationale: str
    authority_type: str
    confidence: float

class MemoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    memory_type: str
    content: str
    relevance_score: float
    created_at: datetime

class ProjectDetail(ProjectResponse):
    model_config = ConfigDict(from_attributes=True)
    team: Optional[TeamResponse] = None
    discussions: List[DiscussionResponse] = []
    tasks: List[TaskResponse] = []
    deliverables: List[Dict[str, Any]] = []

class RoleCreate(BaseModel):
    title: str
    department: str
    capabilities: List[str]
    skills: List[str]

class SkillResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    category: str
    capabilities_provided: List[str]
    domain: str

class AuditResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    entity_type: str
    action: str
    actor_role_id: str
    authority_type_used: str
    created_at: datetime

class HealthResponse(BaseModel):
    status: str
    version: str
    database: str
    roles_count: int
    skills_count: int

class HumanInputRequest(BaseModel):
    message: str
    role_context: Optional[str] = None

class EscalationResolveRequest(BaseModel):
    resolution: str
    rationale: str
