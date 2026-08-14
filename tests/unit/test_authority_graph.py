# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
import pytest
from ai_org_engine.authority.authority_graph import AuthorityGraph
from ai_org_engine.authority.conflict_resolver import AuthorityConflictResolver

def test_add_node():
    g = AuthorityGraph()
    n = g.add_node("inst1", "def1", "Title", ["approve"], ["sec"], 1, [])
    assert n.role_instance_id == "inst1"

def test_who_has():
    g = AuthorityGraph()
    g.add_node("inst1", "def1", "Title", ["veto"], ["security"], 1, [])
    q = g.who_has("veto", "security")
    assert len(q.holders) == 1

def test_can_veto():
    g = AuthorityGraph()
    g.add_node("inst1", "def1", "Title", ["veto"], ["security"], 1, [])
    assert g.can_veto("inst1", "security")
    assert not g.can_approve("inst1", "security")

def test_conflict_resolution():
    g = AuthorityGraph()
    n1 = g.add_node("inst1", "def1", "T1", ["approve"], ["sec"], 1, [])
    n2 = g.add_node("inst2", "def2", "T2", ["veto"], ["sec"], 1, [])
    
    cr = AuthorityConflictResolver()
    res = cr.resolve(n1, n2, "sec", "decision")
    assert res.winner == n2
    assert res.resolution_rule == "veto_wins"

def test_audit_log():
    g = AuthorityGraph()
    g.audit("who_has(veto)", ["inst1"], "allow")
    log = g.get_audit_log()
    assert len(log) == 1
    assert log[0].decision == "allow"

def test_export_graph():
    g = AuthorityGraph()
    g.add_node("inst1", "def1", "Title", ["veto"], ["security"], 1, [])
    exp = g.export_graph()
    assert len(exp["nodes"]) == 1
    assert "audit_count" in exp
