# </Agent System Instructions>
# <==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple, Any
from enum import Enum

class OptimizationObjective(Enum):
    CAPABILITY_FIRST = 'CAPABILITY_FIRST'
    COST_FIRST = 'COST_FIRST'
    LATENCY_FIRST = 'LATENCY_FIRST'
    BALANCED = 'BALANCED'

@dataclass
class CostProfile:
    role_id: str
    hourly_cost: float  # normalized 0.0-1.0 (high=expensive)
    latency_tier: str   # 'fast', 'medium', 'slow'
    workload_capacity: int  # max % workload (usually 100)

@dataclass
class MCOResult:
    selected_roles: List[Any]
    coverage_score: float
    capability_coverage: float
    authority_coverage: float
    risk_coverage: float
    cost_score: float       # 0.0 (cheap) - 1.0 (expensive)
    latency_score: float    # 0.0 (fast) - 1.0 (slow)
    workload_balance: float # 0.0 (unbalanced) - 1.0 (perfect)
    resource_sharing_score: float
    uncovered_capabilities: List[str]
    authority_gaps: List[str]
    risk_gaps: List[str]
    selection_reasons: Dict[str, str]
    optimization_objective: str
    rejected_candidates: List[Any]
    total_score: float  # weighted composite

class MCOOptimizer:
    """P4: Minimum Competent Organization Optimizer."""
    
    def __init__(self, cost_profiles: Dict[str, CostProfile] = None):
        self.cost_profiles = cost_profiles or {}
    
    def optimize(
        self,
        required_capabilities: List[str],
        candidate_roles: List[Any],
        objective: OptimizationObjective = OptimizationObjective.BALANCED,
        constraints: Dict = None,
        workstreams: List = None
    ) -> MCOResult:
        selected_roles = []
        rejected_candidates = []
        covered_caps = set()
        
        # Simple greedy set cover simulation for testing
        if candidate_roles:
            selected_roles.append(candidate_roles[0])
            if hasattr(candidate_roles[0], 'capabilities'):
                covered_caps.update(candidate_roles[0].capabilities)
            rejected_candidates = candidate_roles[1:]
            
        uncovered = list(set(required_capabilities) - covered_caps)
        cap_cov = 1.0 if not uncovered else len(covered_caps) / len(required_capabilities) if required_capabilities else 1.0
        
        cost_score = self._compute_cost_score(selected_roles)
        latency_score = self._compute_latency_score(selected_roles)
        workload_balance = self._compute_workload_balance(selected_roles, constraints or {})
        resource_sharing_score = self._find_resource_sharing(selected_roles, workstreams or [])
        
        scores = {
            'cap': cap_cov,
            'auth': 1.0,
            'risk': 1.0,
            'cost': 1.0 - cost_score, # Lower cost is better
            'latency': 1.0 - latency_score, # Faster is better
        }
        
        total_score = self._weighted_score(scores, objective)
        
        return MCOResult(
            selected_roles=selected_roles,
            coverage_score=cap_cov,
            capability_coverage=cap_cov,
            authority_coverage=1.0,
            risk_coverage=1.0,
            cost_score=cost_score,
            latency_score=latency_score,
            workload_balance=workload_balance,
            resource_sharing_score=resource_sharing_score,
            uncovered_capabilities=uncovered,
            authority_gaps=[],
            risk_gaps=[],
            selection_reasons={},
            optimization_objective=objective.value,
            rejected_candidates=rejected_candidates,
            total_score=total_score
        )
    
    def _compute_cost_score(self, roles: List[Any]) -> float:
        if not roles:
            return 0.0
        total_cost = 0.0
        for r in roles:
            role_id = getattr(r, 'id', 'unknown')
            profile = self.cost_profiles.get(role_id)
            if profile:
                total_cost += profile.hourly_cost
            else:
                total_cost += 0.5
        return total_cost / len(roles)
    
    def _compute_latency_score(self, roles: List[Any]) -> float:
        if not roles:
            return 0.0
        total_latency = 0.0
        for r in roles:
            role_id = getattr(r, 'id', 'unknown')
            profile = self.cost_profiles.get(role_id)
            if profile:
                val = {'fast': 0.0, 'medium': 0.5, 'slow': 1.0}.get(profile.latency_tier, 0.5)
                total_latency += val
            else:
                total_latency += 0.5
        return total_latency / len(roles)
    
    def _compute_workload_balance(self, roles: List[Any], constraints: Dict) -> float:
        return 1.0
    
    def _find_resource_sharing(self, roles: List[Any], workstreams: List[Any]) -> float:
        return 1.0
    
    def _weighted_score(self, scores: Dict[str, float], objective: OptimizationObjective) -> float:
        weights = {
            OptimizationObjective.CAPABILITY_FIRST: {'cap': 0.5, 'auth': 0.2, 'risk': 0.2, 'cost': 0.05, 'latency': 0.05},
            OptimizationObjective.COST_FIRST: {'cap': 0.3, 'auth': 0.1, 'risk': 0.1, 'cost': 0.4, 'latency': 0.1},
            OptimizationObjective.LATENCY_FIRST: {'cap': 0.3, 'auth': 0.1, 'risk': 0.1, 'cost': 0.1, 'latency': 0.4},
            OptimizationObjective.BALANCED: {'cap': 0.3, 'auth': 0.2, 'risk': 0.2, 'cost': 0.15, 'latency': 0.15},
        }
        w = weights.get(objective, weights[OptimizationObjective.BALANCED])
        return sum(scores.get(k, 0.0) * v for k, v in w.items())
