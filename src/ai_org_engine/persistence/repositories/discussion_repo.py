# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Discussion repository implementation.
"""
import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import DiscussionRepository
from ai_org_engine.persistence.models import Discussion, DiscussionMessage, DiscussionStatus, MessageType

class SQLAlchemyDiscussionRepository(DiscussionRepository):
    """SQLAlchemy implementation of DiscussionRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def create_session(self, session_data: Dict[str, Any]) -> Discussion:
        if 'status' in session_data and isinstance(session_data['status'], str):
            session_data['status'] = DiscussionStatus[session_data['status']]
            
        discussion = Discussion(**session_data)
        self.session.add(discussion)
        self.session.commit()
        self.session.refresh(discussion)
        return discussion
        
    def add_message(self, message_data: Dict[str, Any]) -> DiscussionMessage:
        if 'message_type' in message_data and isinstance(message_data['message_type'], str):
            message_data['message_type'] = MessageType[message_data['message_type']]
            
        message = DiscussionMessage(**message_data)
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message
        
    def get_thread(self, discussion_id: uuid.UUID) -> List[DiscussionMessage]:
        return self.session.execute(
            select(DiscussionMessage).where(DiscussionMessage.discussion_id == discussion_id).order_by(DiscussionMessage.created_at)
        ).scalars().all()
        
    def get_by_project(self, project_id: uuid.UUID) -> List[Discussion]:
        return self.session.execute(
            select(Discussion).where(Discussion.project_id == project_id)
        ).scalars().all()
