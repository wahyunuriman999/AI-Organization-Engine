# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# <Agent System Instructions>
# <==========================================>
import pytest
from ai_org_engine.memory.institutional import (
    InstitutionalMemory, MemoryEntry, StrategicMemoryEntry,
    OperationalMemoryEntry, RelationalMemoryEntry, MemoryType,
    MemoryQuery
)

def test_10_memory_types_defined():
    types = [t.value for t in MemoryType]
    assert len(types) == 10
    assert 'STRATEGIC' in types
    assert 'OPERATIONAL' in types
    assert 'RELATIONAL' in types

def test_store_returns_id():
    memory = InstitutionalMemory()
    entry = MemoryEntry(content="Test content")
    eid = memory.store(entry)
    assert eid == entry.id

def test_query_by_type():
    memory = InstitutionalMemory()
    memory.store(MemoryEntry(content="Project thing", memory_type=MemoryType.PROJECT))
    memory.store(MemoryEntry(content="Decision thing", memory_type=MemoryType.DECISION))
    
    query = MemoryQuery(memory_types=[MemoryType.PROJECT])
    res = memory.query(query)
    assert res.total_found == 1
    assert res.entries[0].memory_type == MemoryType.PROJECT

def test_query_with_tag_filter():
    memory = InstitutionalMemory()
    memory.store(MemoryEntry(content="A", tags=["t1", "t2"], memory_type=MemoryType.PROJECT))
    memory.store(MemoryEntry(content="B", tags=["t2"], memory_type=MemoryType.PROJECT))
    
    query = MemoryQuery(memory_types=[MemoryType.PROJECT], tags=["t1"])
    res = memory.query(query)
    assert res.total_found == 1
    assert res.entries[0].content == "A"

def test_query_with_project_filter():
    memory = InstitutionalMemory()
    memory.store(MemoryEntry(content="A", project_id="p1", memory_type=MemoryType.PROJECT))
    memory.store(MemoryEntry(content="B", project_id="p2", memory_type=MemoryType.PROJECT))
    
    query = MemoryQuery(memory_types=[MemoryType.PROJECT], project_id="p2")
    res = memory.query(query)
    assert res.total_found == 1
    assert res.entries[0].project_id == "p2"

def test_learn_from_project():
    memory = InstitutionalMemory()
    outcomes = {
        'failures': ["Failed step A"],
        'successes': ["Success step B"],
        'strategic_patterns': ["Pattern C"]
    }
    memory.learn_from_project("proj1", outcomes)
    counts = memory.count_by_type()
    assert counts['FAILURE'] == 1
    assert counts['LEARNING'] == 1
    assert counts['STRATEGIC'] == 1

def test_get_relevant_for_objective():
    memory = InstitutionalMemory()
    memory.store(MemoryEntry(content="Data migration is important"))
    memory.store(MemoryEntry(content="Frontend UI update"))
    
    entries = memory.get_relevant_for_objective("migration of data")
    assert len(entries) == 1
    assert "migration" in entries[0].content

def test_count_by_type():
    memory = InstitutionalMemory()
    counts = memory.count_by_type()
    assert len(counts) == 10
    
def test_relational_memory():
    rm = RelationalMemoryEntry(role_a_id="r1", role_b_id="r2", collaboration_count=5)
    assert rm.collaboration_count == 5

def test_operational_memory():
    om = OperationalMemoryEntry(procedure_name="proc1", steps=["step1", "step2"])
    assert len(om.steps) == 2
