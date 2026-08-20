# </Agent System Instructions>
# <==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from enum import Enum
import uuid
from datetime import datetime, timezone

class MemoryType(Enum):
    PROJECT = 'PROJECT'
    DECISION = 'DECISION'
    ROLE = 'ROLE'
    TEAM = 'TEAM'
    KNOWLEDGE = 'KNOWLEDGE'
    FAILURE = 'FAILURE'
    LEARNING = 'LEARNING'
    STRATEGIC = 'STRATEGIC'
    OPERATIONAL = 'OPERATIONAL'
    RELATIONAL = 'RELATIONAL'

@dataclass
class MemoryEntry:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    memory_type: MemoryType = MemoryType.KNOWLEDGE
    content: str = ''
    tags: List[str] = field(default_factory=list)
    project_id: Optional[str] = None
    organization_id: Optional[str] = None
    relevance_score: float = 1.0
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class StrategicMemoryEntry(MemoryEntry):
    memory_type: MemoryType = MemoryType.STRATEGIC
    strategic_pattern: str = ''  # e.g. 'always_include_security_review'
    applicable_contexts: List[str] = field(default_factory=list)
    confidence: float = 0.8

@dataclass
class OperationalMemoryEntry(MemoryEntry):
    memory_type: MemoryType = MemoryType.OPERATIONAL
    procedure_name: str = ''
    steps: List[str] = field(default_factory=list)
    average_duration_hours: Optional[float] = None
    success_rate: float = 1.0

@dataclass
class RelationalMemoryEntry(MemoryEntry):
    memory_type: MemoryType = MemoryType.RELATIONAL
    role_a_id: str = ''
    role_b_id: str = ''
    relationship_quality: float = 0.8  # 0=poor, 1=excellent
    collaboration_count: int = 0
    known_conflicts: List[str] = field(default_factory=list)
    known_synergies: List[str] = field(default_factory=list)

@dataclass
class MemoryQuery:
    memory_types: List[MemoryType]
    tags: List[str] = field(default_factory=list)
    project_id: Optional[str] = None
    limit: int = 10
    min_relevance: float = 0.0

@dataclass
class MemoryQueryResult:
    entries: List[MemoryEntry]
    total_found: int
    types_represented: List[str]
    query_time_ms: float

class InstitutionalMemory:
    """10-type institutional memory system with cross-project learning."""
    
    def __init__(self):
        self._store: Dict[str, MemoryEntry] = {}
        self._type_index: Dict[MemoryType, List[str]] = {t: [] for t in MemoryType}
    
    def store(self, entry: MemoryEntry) -> str:
        """Store a memory entry. Returns entry ID."""
        self._store[entry.id] = entry
        self._type_index[entry.memory_type].append(entry.id)
        return entry.id
    
    def query(self, query: MemoryQuery) -> MemoryQueryResult:
        """Query memory by type, tags, project, relevance."""
        import time
        t0 = time.time()
        results = []
        for mtype in query.memory_types:
            ids = self._type_index.get(mtype, [])
            for eid in ids:
                entry = self._store[eid]
                if entry.relevance_score < query.min_relevance:
                    continue
                if query.project_id and entry.project_id and entry.project_id != query.project_id:
                    continue
                if query.tags:
                    if not any(t in entry.tags for t in query.tags):
                        continue
                results.append(entry)
        results.sort(key=lambda e: e.relevance_score, reverse=True)
        limited = results[:query.limit]
        elapsed = (time.time() - t0) * 1000
        return MemoryQueryResult(
            entries=limited,
            total_found=len(results),
            types_represented=list({e.memory_type.value for e in limited}),
            query_time_ms=elapsed
        )
    
    def learn_from_project(self, project_id: str, outcomes: Dict[str, Any]) -> List[str]:
        """Extract learnings from project outcomes and store as LEARNING entries."""
        stored_ids = []
        if outcomes.get('failures'):
            for failure in outcomes['failures'][:5]:
                entry = MemoryEntry(
                    memory_type=MemoryType.FAILURE,
                    content=str(failure),
                    tags=['failure', 'auto-extracted'],
                    project_id=project_id,
                    relevance_score=0.9
                )
                stored_ids.append(self.store(entry))
        if outcomes.get('successes'):
            for success in outcomes['successes'][:5]:
                entry = MemoryEntry(
                    memory_type=MemoryType.LEARNING,
                    content=str(success),
                    tags=['success', 'auto-extracted'],
                    project_id=project_id,
                    relevance_score=0.8
                )
                stored_ids.append(self.store(entry))
        if outcomes.get('strategic_patterns'):
            for pattern in outcomes['strategic_patterns'][:3]:
                entry = StrategicMemoryEntry(
                    content=str(pattern),
                    strategic_pattern=str(pattern),
                    tags=['strategic', 'auto-extracted'],
                    project_id=project_id
                )
                stored_ids.append(self.store(entry))
        return stored_ids
    
    def get_relevant_for_objective(self, objective: str, limit: int = 5) -> List[MemoryEntry]:
        """Get most relevant memories for a given objective (keyword-based)."""
        objective_lower = objective.lower()
        scored = []
        for entry in self._store.values():
            score = 0.0
            content_lower = entry.content.lower()
            words = objective_lower.split()
            for word in words:
                if len(word) > 3 and word in content_lower:
                    score += 0.2
            score = min(score, 1.0)
            if score > 0:
                scored.append((score, entry))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [e for _, e in scored[:limit]]
    
    def count_by_type(self) -> Dict[str, int]:
        return {t.value: len(ids) for t, ids in self._type_index.items()}
    
    def all_types(self) -> List[str]:
        return [t.value for t in MemoryType]
