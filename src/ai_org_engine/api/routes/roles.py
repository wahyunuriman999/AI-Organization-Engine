# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
/roles routes — wired to RoleRegistry from app state.
"""
from __future__ import annotations

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Request

from ai_org_engine.api.schemas import RoleResponse, RoleCreate
from ai_org_engine.roles.role_composer import RoleComposer

router = APIRouter()

def _role_to_response(role) -> RoleResponse:
    # Ensure level and lifecycle_status are strings (using name or value)
    level_str = role.level.name if hasattr(role.level, "name") else str(role.level)
    if level_str.isdigit():
        # Fallback to map digits to strings if needed, but let's just ensure it's a string
        level_map = {"1": "JUNIOR", "2": "MID", "3": "SENIOR", "4": "LEAD", "5": "PRINCIPAL", "6": "EXECUTIVE"}
        level_str = level_map.get(level_str, level_str)
        
    status_str = role.lifecycle_status.name if hasattr(role.lifecycle_status, "name") else str(role.lifecycle_status)
    
    return RoleResponse(
        id=role.id,
        title=role.title,
        department=role.department,
        level=level_str,
        capabilities=role.capabilities,
        lifecycle_status=status_str,
        hierarchical_level=role.hierarchical_level,
    )

@router.get("/", response_model=List[RoleResponse])
async def list_roles(
    request: Request,
    department: Optional[str] = None,
    level: Optional[str] = None,
    capability: Optional[str] = None,
):
    """List roles with optional filters by department, level, or capability."""
    registry = request.app.state.role_registry
    roles = registry.list_all()

    if department:
        roles = [r for r in roles if r.department.lower() == department.lower()]
    if level:
        roles = [r for r in roles if (r.level.value if hasattr(r.level, "value") else str(r.level)).lower() == level.lower()]
    if capability:
        roles = [r for r in roles if capability in r.capabilities]

    return [_role_to_response(r) for r in roles]


@router.get("/search", response_model=List[RoleResponse])
async def search_roles(request: Request, q: str):
    """Full-text search roles by query string."""
    registry = request.app.state.role_registry
    results = registry.search(q)
    return [_role_to_response(r) for r in results]


@router.get("/capabilities/{capability}", response_model=List[RoleResponse])
async def find_roles_by_capability(capability: str, request: Request):
    """Find all roles that have a specific capability."""
    registry = request.app.state.role_registry
    results = registry.find_by_capability(capability)
    return [_role_to_response(r) for r in results]


@router.get("/{role_id}", response_model=RoleResponse)
async def get_role(role_id: str, request: Request):
    """Get role detail by ID."""
    registry = request.app.state.role_registry
    role = registry.get_by_id(role_id)
    if not role:
        raise HTTPException(status_code=404, detail=f"Role '{role_id}' not found")
    return _role_to_response(role)


@router.post("/", response_model=RoleResponse, status_code=201)
async def create_role(role_data: RoleCreate, request: Request):
    """
    Create a custom role via RoleComposer.
    Composes from provided skills and registers in the registry.
    """
    role_reg = request.app.state.role_registry
    skill_reg = request.app.state.skill_registry

    composer = RoleComposer(skill_registry=skill_reg, role_registry=role_reg)
    result = composer.compose_from_skills(role_data.skills)

    if not result.success:
        raise HTTPException(
            status_code=422,
            detail=f"Could not compose role: {result.composition_notes}",
        )

    # Override title from request
    composed = result.role
    composed.title = role_data.title
    composed.department = role_data.department

    role_reg.register(composed)
    return _role_to_response(composed)


@router.patch("/{role_id}/lifecycle")
async def update_role_lifecycle(role_id: str, status: str, request: Request):
    """Update lifecycle status of a role."""
    from ai_org_engine.roles.base_role import RoleLifecycleStatus
    registry = request.app.state.role_registry
    role = registry.get_by_id(role_id)
    if not role:
        raise HTTPException(status_code=404, detail=f"Role '{role_id}' not found")

    try:
        new_status = RoleLifecycleStatus(status.upper())
    except ValueError:
        valid = [s.value for s in RoleLifecycleStatus]
        raise HTTPException(status_code=422, detail=f"Invalid status '{status}'. Valid: {valid}")

    role.lifecycle_status = new_status
    return {"role_id": role_id, "lifecycle_status": new_status.value}
