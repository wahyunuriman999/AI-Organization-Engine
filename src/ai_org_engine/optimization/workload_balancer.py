# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
from dataclasses import dataclass
from typing import List

@dataclass
class WorkloadReport:
    role_id: str
    current_workload: int  # percentage
    capacity: int          # max percentage
    is_overloaded: bool
    tasks: List[str]

@dataclass  
class BalanceResult:
    balanced: bool
    overloaded_roles: List[str]
    underutilized_roles: List[str]
    recommendations: List[str]
    workload_reports: List[WorkloadReport]

class WorkloadBalancer:
    def balance(self, role_instances, work_assignments) -> BalanceResult:
        overloaded = []
        underutilized = []
        reports = []
        for ri in role_instances:
            workload = work_assignments.get(ri, 0)
            report = WorkloadReport(
                role_id=ri,
                current_workload=workload,
                capacity=100,
                is_overloaded=workload > 100,
                tasks=[]
            )
            reports.append(report)
            if workload > 100:
                overloaded.append(ri)
            elif workload < 50:
                underutilized.append(ri)
                
        balanced = len(overloaded) == 0
        recs = self.suggest_rebalance(overloaded, underutilized)
        
        return BalanceResult(
            balanced=balanced,
            overloaded_roles=overloaded,
            underutilized_roles=underutilized,
            recommendations=recs,
            workload_reports=reports
        )
    
    def suggest_rebalance(self, overloaded: List[str], underutilized: List[str]) -> List[str]:
        if not overloaded or not underutilized:
            return []
        return [f"Reassign tasks from {overloaded[0]} to {underutilized[0]}"]
