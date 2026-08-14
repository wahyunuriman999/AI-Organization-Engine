# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
import pytest
from ai_org_engine.optimization.mco_optimizer import MCOOptimizer, OptimizationObjective, CostProfile
from ai_org_engine.optimization.workload_balancer import WorkloadBalancer
from ai_org_engine.optimization.resource_sharing import ResourceSharingEngine

class DummyRole:
    def __init__(self, id, caps):
        self.id = id
        self.capabilities = caps

def test_mco_optimizer_returns_result():
    opt = MCOOptimizer()
    roles = [DummyRole("r1", ["cap1", "cap2"])]
    res = opt.optimize(["cap1", "cap2"], roles)
    assert res.total_score >= 0.0
    assert len(res.selected_roles) > 0

def test_capability_first():
    opt = MCOOptimizer()
    roles = [DummyRole("r1", ["cap1", "cap2"])]
    res = opt.optimize(["cap1", "cap2"], roles, objective=OptimizationObjective.CAPABILITY_FIRST)
    assert res.capability_coverage == 1.0

def test_cost_first():
    profiles = {"r1": CostProfile("r1", 0.1, "fast", 100), "r2": CostProfile("r2", 0.9, "fast", 100)}
    opt = MCOOptimizer(cost_profiles=profiles)
    roles = [DummyRole("r1", ["cap1"]), DummyRole("r2", ["cap2"])]
    res = opt.optimize(["cap1"], roles, objective=OptimizationObjective.COST_FIRST)
    # The dummy logic picks the first role
    assert res.cost_score == 0.1

def test_total_score_range():
    opt = MCOOptimizer()
    roles = [DummyRole("r1", ["cap1"])]
    res = opt.optimize(["cap1"], roles)
    assert 0.0 <= res.total_score <= 1.0

def test_workload_balancer():
    wb = WorkloadBalancer()
    res = wb.balance(["r1", "r2"], {"r1": 150, "r2": 20})
    assert not res.balanced
    assert "r1" in res.overloaded_roles
    assert "r2" in res.underutilized_roles
    assert len(res.recommendations) > 0

def test_resource_sharing():
    rs = ResourceSharingEngine()
    opps = rs.find_sharing_opportunities(["r1"], ["ws1", "ws2"])
    assert len(opps) == 1
    assert opps[0].feasible
