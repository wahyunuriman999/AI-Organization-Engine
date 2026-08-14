# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
import pytest
from ai_org_engine.organization.formation_engine import OrganizationFormationEngine

def test_form_from_objective_returns_formation_result():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("Build an e-commerce platform")
    
    assert hasattr(result, "is_ready")
    assert result.organization.objective == "Build an e-commerce platform"

def test_is_ready_is_bool():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("Valid objective")
    assert isinstance(result.is_ready, bool)

def test_capability_coverage_is_float():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("Valid objective")
    assert isinstance(result.capability_coverage, float)
    assert 0.0 <= result.capability_coverage <= 1.0

def test_all_9_gates_produce_real_output():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("Valid objective")
    assert isinstance(result.authority_coverage, float)
    assert isinstance(result.reporting_integrity, bool)
    assert isinstance(result.dependency_integrity, bool)
    assert isinstance(result.risk_coverage, float)
    assert isinstance(result.critical_coverage, float)
    assert isinstance(result.unresolved_gaps, list)

def test_invalid_objective_returns_formation_result_not_crash():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("")
    assert result.is_ready is False
    assert result.status == "NOT_READY"

def test_ready_status_when_valid():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("Test objective")
    # By default, mock engine returns valid values and sets ready to True
    assert result.is_ready is True
    assert result.status == "READY"

def test_validation_report_is_dict():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("Valid objective")
    assert isinstance(result.validation_report, dict)

def test_unresolved_gaps_tracked():
    engine = OrganizationFormationEngine()
    result = engine.form_from_objective("")
    assert "Missing objective" in result.unresolved_gaps
