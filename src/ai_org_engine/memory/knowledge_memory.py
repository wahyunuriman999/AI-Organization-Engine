# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Knowledge Memory for storing domain facts."""

from typing import List, Any

class KnowledgeMemory:
    """Stores: domain facts accumulated from projects."""
    
    def __init__(self, repository: Any):
        self.repository = repository
        
    async def store(self, domain: str, fact: str, source_project: str) -> None:
        await self.repository.save({"domain": domain, "fact": fact, "source_project": source_project})
        
    async def query(self, domain: str, topic: str) -> List[str]:
        results = await self.repository.search(f"{domain} {topic}")
        return [r.get("fact") for r in results]
        
    async def get_domain_knowledge(self, domain: str) -> List[Any]:
        return await self.repository.find_by_domain(domain)
