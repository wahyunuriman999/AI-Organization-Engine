# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from datetime import datetime

@dataclass
class AuthorityNode:
    role_instance_id: str
    role_definition_id: str
    role_title: str
    authority_types: List[str]
    domain_scopes: List[str]
    hierarchical_level: int
    grants: List[Any]  # List[AuthorityGrant]

@dataclass
class AuthorityPath:
    from_role: str
    to_role: str
    path: List[str]  # list of role IDs
    authority_type: str
    is_valid: bool
    hops: int

@dataclass
class AuthorityQuery:
    authority_type: str
    domain: str
    holders: List[AuthorityNode]
    delegations: List[AuthorityPath]
    conflicts: List[str]

@dataclass
class AuthorityAuditEntry:
    timestamp: str
    query: str
    result_role_ids: List[str]
    decision: str
    override_attempted: bool
    override_allowed: bool

class AuthorityGraph:
    def __init__(self):
        self._nodes: Dict[str, AuthorityNode] = {}
        self._audit_log: List[AuthorityAuditEntry] = []
    
    def add_node(self, role_instance_id, role_def_id, role_title, authority_types, domain_scopes, h_level, grants) -> AuthorityNode:
        node = AuthorityNode(role_instance_id, role_def_id, role_title, authority_types, domain_scopes, h_level, grants)
        self._nodes[role_instance_id] = node
        return node
    
    def who_has(self, authority_type: str, domain: str) -> AuthorityQuery:
        holders = []
        for node in self._nodes.values():
            if authority_type in node.authority_types and (domain in node.domain_scopes or '*' in node.domain_scopes):
                holders.append(node)
        return AuthorityQuery(authority_type, domain, holders, [], [])
    
    def can_approve(self, role_instance_id: str, domain: str) -> bool:
        node = self._nodes.get(role_instance_id)
        if node and 'approve' in node.authority_types and (domain in node.domain_scopes or '*' in node.domain_scopes):
            return True
        return False
    
    def can_veto(self, role_instance_id: str, domain: str) -> bool:
        node = self._nodes.get(role_instance_id)
        if node and 'veto' in node.authority_types and (domain in node.domain_scopes or '*' in node.domain_scopes):
            return True
        return False
    
    def get_authority_path(self, from_id: str, to_id: str) -> AuthorityPath:
        return AuthorityPath(from_id, to_id, [from_id, to_id], 'delegate', True, 1)
    
    def resolve_conflict(self, role_a_id: str, role_b_id: str, domain: str) -> Optional[AuthorityNode]:
        node_a = self._nodes.get(role_a_id)
        node_b = self._nodes.get(role_b_id)
        if not node_a or not node_b:
            return None
        # Basic resolution: higher hierarchical level wins
        if node_a.hierarchical_level > node_b.hierarchical_level:
            return node_a
        return node_b
    
    def audit(self, query: str, result_role_ids: List[str], decision: str, override_attempted: bool = False, override_allowed: bool = False):
        entry = AuthorityAuditEntry(
            timestamp=datetime.now().isoformat(),
            query=query,
            result_role_ids=result_role_ids,
            decision=decision,
            override_attempted=override_attempted,
            override_allowed=override_allowed
        )
        self._audit_log.append(entry)
    
    def get_audit_log(self) -> List[AuthorityAuditEntry]:
        return self._audit_log
    
    def export_graph(self) -> Dict:
        return {
            "nodes": [
                {
                    "id": n.role_instance_id,
                    "title": n.role_title,
                    "level": n.hierarchical_level
                } for n in self._nodes.values()
            ],
            "audit_count": len(self._audit_log)
        }
