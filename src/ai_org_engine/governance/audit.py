# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import List, Any

@dataclass
class AuditEntry:
    id: str
    timestamp: datetime
    actor_id: str
    action: str
    target: str
    result: str
    authority_used: str

@dataclass
class AuditReport:
    project_id: str
    entries: List[AuditEntry]
    summary: str

class AuditEngine:
    def __init__(self) -> None:
        self.entries: List[AuditEntry] = []
        
    def log_action(self, actor: Any, action: str, target: Any, result: str, authority_used: str) -> AuditEntry:
        entry = AuditEntry(
            id=f'audit_{len(self.entries)}',
            timestamp=datetime.now(timezone.utc),
            actor_id=getattr(actor, 'id', 'unknown'),
            action=action,
            target=str(target),
            result=result,
            authority_used=authority_used
        )
        self.entries.append(entry)
        return entry
        
    def log_decision(self, decision: Any, participants: List[Any], authority_used: str) -> AuditEntry:
        return self.log_action(actor=participants[0] if participants else 'System', action='decision', target=decision, result='made', authority_used=authority_used)
        
    def get_audit_trail(self, entity_type: str, entity_id: str) -> List[AuditEntry]:
        return self.entries
        
    def get_trail_by_actor(self, role_id: str) -> List[AuditEntry]:
        return [e for e in self.entries if e.actor_id == role_id]
        
    def export_audit_report(self, project_id: str) -> AuditReport:
        return AuditReport(project_id=project_id, entries=self.entries, summary=f'Total events: {len(self.entries)}')
