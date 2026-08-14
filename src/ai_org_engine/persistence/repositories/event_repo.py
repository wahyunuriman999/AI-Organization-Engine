# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Event repository implementation.
"""
from typing import Any, Dict, List
from sqlalchemy.orm import Session
from sqlalchemy import select
from datetime import datetime

from ai_org_engine.persistence.interfaces import EventRepository
from ai_org_engine.persistence.models import Event

class SQLAlchemyEventRepository(EventRepository):
    """SQLAlchemy implementation of EventRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def store(self, event_data: Dict[str, Any]) -> Event:
        evt = Event(**event_data)
        self.session.add(evt)
        self.session.commit()
        self.session.refresh(evt)
        return evt
        
    def get_by_type(self, event_type: str) -> List[Event]:
        return self.session.execute(
            select(Event).where(Event.event_type == event_type)
        ).scalars().all()
        
    def get_recent(self, limit: int = 100) -> List[Event]:
        return self.session.execute(
            select(Event).order_by(Event.created_at.desc()).limit(limit)
        ).scalars().all()
        
    def replay(self, from_timestamp: datetime) -> List[Event]:
        return self.session.execute(
            select(Event).where(Event.created_at >= from_timestamp).order_by(Event.created_at)
        ).scalars().all()
