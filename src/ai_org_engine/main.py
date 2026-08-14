# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ai_org_engine.api.routes import api_router
from ai_org_engine.api.middleware import AuthMiddleware, LoggingMiddleware, ErrorHandlingMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    # TODO: init database, seed roles/skills if empty
    yield
    # TODO: cleanup

app = FastAPI(
    title="AI Organization Engine",
    version="0.1.0",
    description="API for managing dynamic AI Organizations",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(ErrorHandlingMiddleware)
app.add_middleware(LoggingMiddleware)
# app.add_middleware(AuthMiddleware)

app.include_router(api_router)

@app.get("/")
async def root():
    return {"message": "AI Organization Engine API is running. Check /docs for API documentation."}
