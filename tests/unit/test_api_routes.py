# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest
from fastapi.testclient import TestClient
from ai_org_engine.main import app

# This mock is for the client, so it won't actually trigger real LLM unless properly configured
# But we test the FastAPI routing layer
client = TestClient(app)

def test_health_check():
    # Since lifespan is mocked or not running fully in TestClient, we test the basic route
    with TestClient(app) as c:
        response = c.get("/api/v1/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"

def test_get_roles():
    with TestClient(app) as c:
        response = c.get("/api/v1/roles")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

def test_search_roles():
    with TestClient(app) as c:
        response = c.get("/api/v1/roles/search?q=engineer")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

def test_get_projects_empty():
    with TestClient(app) as c:
        response = c.get("/api/v1/projects")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        
def test_create_project_validation_error():
    with TestClient(app) as c:
        response = c.post("/api/v1/projects", json={"name": "Test"}) # Missing objective
        assert response.status_code == 422
