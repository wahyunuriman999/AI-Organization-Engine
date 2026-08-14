# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Decision repository implementation.
"""
import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import DecisionRepository
from ai_org_engine.persistence.models import Decision, AuthorityType

class SQLAlchemyDecisionRepository(DecisionRepository):
    """SQLAlchemy implementation of DecisionRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def record(self, decision_data: Dict[str, Any]) -> Decision:
        if 'authority_type' in decision_data and isinstance(decision_data['authority_type'], str):
            decision_data['authority_type'] = AuthorityType[decision_data['authority_type']]
            
        decision = Decision(**decision_data)
        self.session.add(decision)
        self.session.commit()
        self.session.refresh(decision)
        return decision
        
    def find_by_topic(self, topic: str) -> List[Decision]:
        return self.session.execute(
            select(Decision).where(Decision.topic.ilike(f"%{topic}%"))
        ).scalars().all()
        
    def get_related(self, decision_id: uuid.UUID) -> List[Decision]:
        # Typically would require relationships or tags to implement properly
        return []
        
    def list_all(self) -> List[Decision]:
        return self.session.execute(select(Decision)).scalars().all()
