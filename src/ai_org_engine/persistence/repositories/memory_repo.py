# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Memory repository implementation.
"""
import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import MemoryRepository
from ai_org_engine.persistence.models import MemoryEntry, MemoryType

class SQLAlchemyMemoryRepository(MemoryRepository):
    """SQLAlchemy implementation of MemoryRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def store(self, memory_data: Dict[str, Any]) -> MemoryEntry:
        if 'memory_type' in memory_data and isinstance(memory_data['memory_type'], str):
            memory_data['memory_type'] = MemoryType[memory_data['memory_type']]
            
        memory = MemoryEntry(**memory_data)
        self.session.add(memory)
        self.session.commit()
        self.session.refresh(memory)
        return memory
        
    def query(self, search_query: str) -> List[MemoryEntry]:
        return self.session.execute(
            select(MemoryEntry).where(MemoryEntry.content.ilike(f"%{search_query}%"))
        ).scalars().all()
        
    def get_by_type(self, memory_type: str) -> List[MemoryEntry]:
        m_type = MemoryType[memory_type]
        return self.session.execute(
            select(MemoryEntry).where(MemoryEntry.memory_type == m_type)
        ).scalars().all()
        
    def get_by_project(self, project_id: uuid.UUID) -> List[MemoryEntry]:
        return self.session.execute(
            select(MemoryEntry).where(MemoryEntry.project_id == project_id)
        ).scalars().all()
