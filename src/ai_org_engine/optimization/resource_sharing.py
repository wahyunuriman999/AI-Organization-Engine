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
class SharingOpportunity:
    role_definition_id: str
    can_serve_workstreams: List[str]
    estimated_workload_per_workstream: int
    total_workload: int
    feasible: bool  # feasible if total_workload <= 100
    savings: str    # e.g. 'Saves 1 role slot'

class ResourceSharingEngine:
    def find_sharing_opportunities(self, roles, workstreams) -> List[SharingOpportunity]:
        opps = []
        for r in roles:
            # mock logic
            opp = SharingOpportunity(
                role_definition_id=getattr(r, 'id', r),
                can_serve_workstreams=workstreams,
                estimated_workload_per_workstream=20,
                total_workload=20 * len(workstreams),
                feasible=(20 * len(workstreams) <= 100),
                savings="Saves 1 role slot" if len(workstreams) > 1 else ""
            )
            opps.append(opp)
        return opps
    
    def apply_sharing(self, opportunities: List[SharingOpportunity], plan) -> dict:
        return {"plan": plan, "applied_opportunities": len(opportunities)}
