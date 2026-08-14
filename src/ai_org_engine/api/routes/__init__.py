# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from fastapi import APIRouter

from .health import router as health_router
from .projects import router as projects_router
from .roles import router as roles_router
from .skills import router as skills_router
from .teams import router as teams_router
from .discussions import router as discussions_router
from .tasks import router as tasks_router
from .memory import router as memory_router
from .governance import router as governance_router

api_router = APIRouter()
api_router.include_router(health_router, prefix="/api/v1", tags=["Health"])
api_router.include_router(projects_router, prefix="/api/v1/projects", tags=["Projects"])
api_router.include_router(roles_router, prefix="/api/v1/roles", tags=["Roles"])
api_router.include_router(skills_router, prefix="/api/v1/skills", tags=["Skills"])
api_router.include_router(teams_router, prefix="/api/v1/teams", tags=["Teams"])
api_router.include_router(discussions_router, prefix="/api/v1/discussions", tags=["Discussions"])
api_router.include_router(tasks_router, prefix="/api/v1/tasks", tags=["Tasks"])
api_router.include_router(memory_router, prefix="/api/v1/memory", tags=["Memory"])
api_router.include_router(governance_router, prefix="/api/v1/governance", tags=["Governance"])
