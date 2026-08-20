# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
/health route — real health check using app state registries.
"""
from fastapi import APIRouter, Request
from ai_org_engine.api.schemas import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["health"])
async def get_health(request: Request):
    """
    System health check.
    Returns real counts from loaded registries.
    """
    role_reg = getattr(request.app.state, "role_registry", None)
    skill_reg = getattr(request.app.state, "skill_registry", None)

    roles_count = len(role_reg.list_all()) if role_reg else 0
    skills_count = len(skill_reg.list_all()) if skill_reg else 0

    return HealthResponse(
        status="ok",
        version="1.0.0",
        database="in-memory",
        roles_count=roles_count,
        skills_count=skills_count,
    )
