# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import uuid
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
            id=str(uuid.uuid4()),
            timestamp=datetime.now(timezone.utc),
            actor_id=getattr(actor, 'id', str(actor) if isinstance(actor, str) else 'unknown'),
            action=action,
            target=str(target),
            result=result,
            authority_used=authority_used
        )
        self.entries.append(entry)
        return entry
        
    def log_decision(self, decision: Any, participants: List[Any], authority_used: str) -> AuditEntry:
        actor_id = getattr(participants[0], 'id', str(participants[0])) if participants else 'System'
        return self.log_action(
            actor=actor_id,
            action='decision',
            target=getattr(decision, 'topic', str(decision)),
            result='made',
            authority_used=authority_used
        )
        
    def get_audit_trail(self, entity_type: str, entity_id: str) -> List[AuditEntry]:
        # Filter by target containing the entity_id
        return [e for e in self.entries if entity_id in e.target]
        
    def get_trail_by_actor(self, role_id: str) -> List[AuditEntry]:
        return [e for e in self.entries if e.actor_id == role_id]
        
    def export_audit_report(self, project_id: str) -> AuditReport:
        # In memory, we just return all entries for now. In real persistence, we'd filter by project_id
        project_entries = [e for e in self.entries if project_id in e.target] if self.entries else []
        return AuditReport(
            project_id=project_id,
            entries=project_entries,
            summary=f'Total events: {len(project_entries)}'
        )
