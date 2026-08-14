# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Default event handlers.
"""
import logging
from typing import Any

from ai_org_engine.events.types import OrgEvent
from ai_org_engine.persistence.interfaces import AuditRepository

logger = logging.getLogger(__name__)

class LoggingHandler:
    """Handles logging of events."""
    
    def __call__(self, event: OrgEvent) -> None:
        logger.info(f"Event received: {event.event_type} from {event.source}. Payload: {event.payload}")

class AuditHandler:
    """Handles auditing of events by writing them to AuditRepository."""
    
    def __init__(self, audit_repo: AuditRepository):
        self.audit_repo = audit_repo
        
    def __call__(self, event: OrgEvent) -> None:
        self.audit_repo.log_event({
            "entity_type": "Event",
            "entity_id": str(event.event_id),
            "action": event.event_type,
            "details": event.payload,
            "actor_role_id": None, # Could extract if present in payload
            "authority_type_used": None
        })

class MetricsHandler:
    """Handles metrics collection for events."""
    
    def __call__(self, event: OrgEvent) -> None:
        # Placeholder for actual metrics logic (e.g. Prometheus, Datadog)
        pass
