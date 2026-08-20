# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

import os
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from ai_org_engine.api.routes import api_router
from ai_org_engine.api.middleware import AuthMiddleware, LoggingMiddleware, ErrorHandlingMiddleware
from ai_org_engine.roles.catalogue import get_all_roles
from ai_org_engine.skills.catalogue import get_all_skills
from ai_org_engine.roles.role_registry import RoleRegistry
from ai_org_engine.skills.skill_registry import SkillRegistry

logger = logging.getLogger(__name__)

# Application-level singletons — populated during lifespan startup
role_registry = RoleRegistry()
skill_registry = SkillRegistry()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup: seed role/skill registries. Shutdown: flush resources."""
    logger.info("AI Organization Engine starting up...")

    # Seed registries from catalogues
    for role in get_all_roles():
        role_registry.register(role)
    logger.info(f"Loaded {len(role_registry.list_all())} roles")

    for skill in get_all_skills():
        skill_registry.register(skill)
    logger.info(f"Loaded {len(skill_registry.list_all())} skills")

    # Attach to app state so routes can access
    app.state.role_registry = role_registry
    app.state.skill_registry = skill_registry

    yield

    logger.info("AI Organization Engine shutting down.")


# ---- CORS configuration ---------------------------------------------------
# Allow_credentials=True requires an explicit origin list (not wildcard).
# Read allowed origins from env; default to localhost for development.
_raw_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:8080")
_allowed_origins: list[str] = [o.strip() for o in _raw_origins.split(",") if o.strip()]

app = FastAPI(
    title="AI Organization Engine",
    version="1.0.0",
    description=(
        "Autonomous AI Organization OS — form competent teams, conduct structured decisions, "
        "execute work, and learn from every project."
    ),
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=_allowed_origins,        # explicit list, NOT wildcard
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type", "X-Request-ID"],
)
app.add_middleware(ErrorHandlingMiddleware)
app.add_middleware(LoggingMiddleware)
app.add_middleware(AuthMiddleware)        # AUTH: active — requires API_KEY env var (optional; skipped if unset)

app.include_router(api_router)


@app.get("/", tags=["health"])
async def root():
    return {
        "service": "AI Organization Engine",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }
