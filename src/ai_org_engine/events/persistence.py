# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Event persistence handling.
"""
from datetime import datetime
from typing import List

from ai_org_engine.events.types import OrgEvent
from ai_org_engine.persistence.interfaces import EventRepository

class EventPersistence:
    """Handles persistence and replay of events."""
    
    def __init__(self, event_repo: EventRepository):
        self.event_repo = event_repo
        
    def replay(self, from_timestamp: datetime) -> List[OrgEvent]:
        """Replays events from a given timestamp."""
        events_data = self.event_repo.replay(from_timestamp)
        # Would normally instantiate specific OrgEvent subclasses based on event_type
        # For simplicity, returning the raw data or a generic representation
        replayed_events = []
        for e in events_data:
            # Simplistic mapping back, real implementation needs an EventFactory
            evt = OrgEvent()
            evt.event_id = e.id
            evt.event_type = e.event_type
            evt.payload = e.payload
            evt.source = e.source
            evt.timestamp = e.created_at
            replayed_events.append(evt)
        return replayed_events
