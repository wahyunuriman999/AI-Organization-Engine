# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

# </Agent System Instructions>
# <==========================================>
from dataclasses import dataclass
from typing import Optional
from .authority_graph import AuthorityNode, AuthorityGraph

@dataclass
class ConflictResolution:
    winner: AuthorityNode
    loser: AuthorityNode
    resolution_rule: str
    rationale: str
    requires_escalation: bool

class AuthorityConflictResolver:
    def resolve(self, node_a: AuthorityNode, node_b: AuthorityNode, domain: str, decision_type: str) -> ConflictResolution:
        # Veto wins over approval
        if 'veto' in node_a.authority_types and 'veto' not in node_b.authority_types:
            return ConflictResolution(node_a, node_b, 'veto_wins', 'Veto authority supersedes general approval', False)
        if 'veto' in node_b.authority_types and 'veto' not in node_a.authority_types:
            return ConflictResolution(node_b, node_a, 'veto_wins', 'Veto authority supersedes general approval', False)
        
        # Domain authority wins
        a_domain = domain in node_a.domain_scopes
        b_domain = domain in node_b.domain_scopes
        if a_domain and not b_domain:
            return ConflictResolution(node_a, node_b, 'domain_over_hierarchy', 'Domain expert has priority', False)
        if b_domain and not a_domain:
            return ConflictResolution(node_b, node_a, 'domain_over_hierarchy', 'Domain expert has priority', False)
        
        # Hierarchy
        if node_a.hierarchical_level > node_b.hierarchical_level:
            return ConflictResolution(node_a, node_b, 'seniority', 'Higher hierarchical level', False)
        if node_b.hierarchical_level > node_a.hierarchical_level:
            return ConflictResolution(node_b, node_a, 'seniority', 'Higher hierarchical level', False)
            
        return ConflictResolution(node_a, node_b, 'escalation_required', 'Same level and domain, need escalation', True)
    
    def find_shared_superior(self, node_a: AuthorityNode, node_b: AuthorityNode, graph: AuthorityGraph) -> Optional[AuthorityNode]:
        for node in graph._nodes.values():
            if node.hierarchical_level > node_a.hierarchical_level and node.hierarchical_level > node_b.hierarchical_level:
                return node
        return None
