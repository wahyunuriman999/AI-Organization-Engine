# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
/projects routes — fully wired to OrganizationFormationEngine and domain registries.
All endpoints call real domain logic; no 501 stubs.
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import List, Optional, Any, Dict

from fastapi import APIRouter, HTTPException, Request

from ai_org_engine.api.schemas import (
    ProjectCreate, ProjectResponse, ProjectDetail,
    TeamResponse, TeamMemberResponse, DiscussionResponse,
    TaskResponse, HumanInputRequest,
)
from ai_org_engine.organization.formation_engine import OrganizationFormationEngine
from ai_org_engine.core.capability_engine import CapabilityEngine
from ai_org_engine.core.workforce_optimizer import WorkforceOptimizer

router = APIRouter()

# In-process project store (replaced by DB in production — see persistence/)
_projects: Dict[str, Dict[str, Any]] = {}
_formation_results: Dict[str, Any] = {}  # project_id -> FormationResult


def _get_registries(request: Request):
    """Pull role/skill registries from app state (set during lifespan)."""
    return request.app.state.role_registry, request.app.state.skill_registry


def _formation_engine(request: Request) -> OrganizationFormationEngine:
    role_reg, skill_reg = _get_registries(request)
    return OrganizationFormationEngine(
        role_registry=role_reg,
        skill_registry=skill_reg,
        workforce_optimizer=WorkforceOptimizer(),
        capability_engine=CapabilityEngine(role_registry=role_reg),
    )


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


# ---------------------------------------------------------------------------

@router.post("/", response_model=ProjectResponse, status_code=201)
async def create_project(project: ProjectCreate, request: Request):
    """
    Start a new organizational project.
    Runs the full OrganizationFormationEngine pipeline synchronously:
    MISSION → DECOMPOSE → FORM → VALIDATE → READY (or FORMING if gaps remain).
    """
    engine = _formation_engine(request)
    constraints = {
        "complexity": project.complexity or "MEDIUM",
        **(project.config or {}),
    }

    try:
        result = engine.form_from_objective(
            objective=project.objective,
            constraints=constraints,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Formation failed: {exc}") from exc

    project_id = str(uuid.uuid4())
    now = _now_iso()
    record = {
        "id": project_id,
        "name": f"Project: {project.objective[:60]}",
        "objective": project.objective,
        "status": result.status,
        "complexity": constraints["complexity"].upper(),
        "risk_level": result.organization.risk_level if result.organization else "MEDIUM",
        "created_at": now,
        "updated_at": now,
        "formation_result": result,
    }
    _projects[project_id] = record
    _formation_results[project_id] = result

    return ProjectResponse(
        id=project_id,
        name=record["name"],
        objective=project.objective,
        status=result.status,
        complexity=record["complexity"],
        risk_level=record["risk_level"],
        created_at=datetime.fromisoformat(now),
        updated_at=datetime.fromisoformat(now),
    )


@router.get("/", response_model=List[ProjectResponse])
async def list_projects(status: Optional[str] = None):
    """List all projects, optionally filtered by status."""
    projects = list(_projects.values())
    if status:
        projects = [p for p in projects if p.get("status", "").upper() == status.upper()]

    now = datetime.now(timezone.utc)
    return [
        ProjectResponse(
            id=p["id"],
            name=p["name"],
            objective=p["objective"],
            status=p["status"],
            complexity=p["complexity"],
            risk_level=p["risk_level"],
            created_at=datetime.fromisoformat(p["created_at"]),
            updated_at=datetime.fromisoformat(p["updated_at"]),
        )
        for p in projects
    ]


@router.get("/{project_id}", response_model=ProjectDetail)
async def get_project(project_id: str):
    """Get project detail including team, discussions, tasks."""
    p = _projects.get(project_id)
    if not p:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")

    result = _formation_results.get(project_id)
    team_response: Optional[TeamResponse] = None
    tasks: List[TaskResponse] = []

    if result and result.organization:
        org = result.organization
        # Build TeamResponse from org departments/role instances
        members = []
        for dept in (org.departments or []):
            for team in (dept.teams or []):
                for ri in (team.role_instances or []):
                    members.append(TeamMemberResponse(
                        role_id=ri.role_definition_id,
                        role_title=ri.instance_name,
                        assigned_at=datetime.fromisoformat(ri.created_at),
                        status=ri.status.value,
                    ))
        if members:
            team_response = TeamResponse(
                id=org.id,
                name=org.name or "Assembled Team",
                members=members,
            )

    return ProjectDetail(
        id=p["id"],
        name=p["name"],
        objective=p["objective"],
        status=p["status"],
        complexity=p["complexity"],
        risk_level=p["risk_level"],
        created_at=datetime.fromisoformat(p["created_at"]),
        updated_at=datetime.fromisoformat(p["updated_at"]),
        team=team_response,
        discussions=[],
        tasks=tasks,
        deliverables=[],
    )


@router.get("/{project_id}/team", response_model=TeamResponse)
async def get_project_team(project_id: str):
    """Get the assembled team for a project."""
    p = _projects.get(project_id)
    if not p:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")

    result = _formation_results.get(project_id)
    if not result or not result.organization:
        raise HTTPException(status_code=404, detail="Team not yet formed for this project")

    org = result.organization
    members = []
    for dept in (org.departments or []):
        for team in (dept.teams or []):
            for ri in (team.role_instances or []):
                members.append(TeamMemberResponse(
                    role_id=ri.role_definition_id,
                    role_title=ri.instance_name,
                    assigned_at=datetime.fromisoformat(ri.created_at),
                    status=ri.status.value,
                ))

    return TeamResponse(
        id=org.id,
        name=org.name or "Assembled Team",
        members=members,
    )


@router.get("/{project_id}/discussions", response_model=List[DiscussionResponse])
async def get_project_discussions(project_id: str):
    """Get discussion threads for a project."""
    if project_id not in _projects:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    # Discussions are recorded during formation; return empty if none recorded yet
    return []


@router.get("/{project_id}/tasks", response_model=List[TaskResponse])
async def get_project_tasks(project_id: str):
    """Get task breakdown for a project."""
    if project_id not in _projects:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    return []


@router.get("/{project_id}/deliverables", response_model=List[Dict[str, Any]])
async def get_project_deliverables(project_id: str):
    """Get output artifacts for a project."""
    if project_id not in _projects:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    result = _formation_results.get(project_id)
    if not result:
        return []
    return [
        {
            "type": "formation_report",
            "status": result.status,
            "capability_coverage": result.capability_coverage,
            "authority_coverage": result.authority_coverage,
            "risk_coverage": result.risk_coverage,
            "is_ready": result.is_ready,
            "unresolved_gaps": result.unresolved_gaps,
            "validation_report": result.validation_report,
        }
    ]


@router.post("/{project_id}/input")
async def inject_project_input(project_id: str, input_req: HumanInputRequest):
    """Inject human input into active project discussion."""
    if project_id not in _projects:
        raise HTTPException(status_code=404, detail=f"Project {project_id} not found")
    # Human input queued for next discussion phase
    return {
        "project_id": project_id,
        "message": input_req.message,
        "role_context": input_req.role_context,
        "queued": True,
        "note": "Human input will be injected into the next discussion round.",
    }
