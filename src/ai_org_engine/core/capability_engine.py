# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Capability Engine for extracting required capabilities from objectives."""

from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class Capability:
    name: str
    category: str
    priority: str  # CRITICAL, HIGH, MEDIUM, LOW
    description: str

@dataclass
class CapabilityAnalysis:
    capabilities: List[Capability]
    complexity: str
    risk_level: str

@dataclass
class CapabilityGap:
    capability: Capability
    reason: str
    suggested_resolution: str

@dataclass
class GapResolution:
    resolved: bool
    role_assigned: Any = None
    new_role_created: bool = False

class CapabilityEngine:
    """Analyzes and resolves capability requirements."""
    
    def __init__(self, llm_router: Any):
        self.llm_router = llm_router
        
    async def analyze(self, project: Any) -> CapabilityAnalysis:
        """Uses LLM to extract required capabilities from project objective."""
        # Simulated LLM call for now
        prompt = f"Analyze capabilities for objective: {project.objective}"
        if self.llm_router:
            response = await self.llm_router.generate(prompt)
        else:
            response = "Simulated response"
        
        # Parsing logic simulated
        return CapabilityAnalysis(
            capabilities=[
                Capability(name="System Design", category="Engineering", priority="CRITICAL", description="Design architecture"),
                Capability(name="Implementation", category="Engineering", priority="HIGH", description="Write code")
            ],
            complexity="HIGH",
            risk_level="MEDIUM"
        )
        
    def find_capability_gaps(self, required: List[Capability], available: List[Any]) -> List[CapabilityGap]:
        """Identifies gaps between required and available capabilities."""
        gaps = []
        available_names = {c.name for role in available for c in role.capabilities}
        for req in required:
            if req.name not in available_names:
                gaps.append(CapabilityGap(
                    capability=req,
                    reason="No existing role covers this capability.",
                    suggested_resolution="Create new role or upskill existing."
                ))
        return gaps
        
    async def resolve_gap(self, gap: CapabilityGap, role_registry: Any, skill_registry: Any) -> GapResolution:
        """Resolves a capability gap."""
        # Check if existing role covers gap
        roles = await role_registry.find_by_capability(gap.capability.name)
        if roles:
            return GapResolution(resolved=True, role_assigned=roles[0])
            
        # Check skill composition
        skills = await skill_registry.find_by_capability(gap.capability.name)
        if skills:
            # Trigger role generation (stubbed)
            return GapResolution(resolved=True, new_role_created=True)
            
        return GapResolution(resolved=False)
