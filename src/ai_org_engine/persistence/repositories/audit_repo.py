# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Audit repository implementation.
"""
from datetime import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import AuditRepository
from ai_org_engine.persistence.models import AuditLog, AuthorityType

class SQLAlchemyAuditRepository(AuditRepository):
    """SQLAlchemy implementation of AuditRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def log_event(self, log_data: Dict[str, Any]) -> AuditLog:
        if 'authority_type_used' in log_data and isinstance(log_data['authority_type_used'], str):
            log_data['authority_type_used'] = AuthorityType[log_data['authority_type_used']]
            
        log = AuditLog(**log_data)
        self.session.add(log)
        self.session.commit()
        self.session.refresh(log)
        return log
        
    def get_trail(self, start_time: datetime, end_time: datetime) -> List[AuditLog]:
        return self.session.execute(
            select(AuditLog).where(AuditLog.created_at >= start_time, AuditLog.created_at <= end_time).order_by(AuditLog.created_at)
        ).scalars().all()
        
    def get_by_entity(self, entity_type: str, entity_id: str) -> List[AuditLog]:
        return self.session.execute(
            select(AuditLog).where(AuditLog.entity_type == entity_type, AuditLog.entity_id == entity_id).order_by(AuditLog.created_at)
        ).scalars().all()
