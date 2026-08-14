# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Skill repository implementation.
"""
import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import SkillRepository
from ai_org_engine.persistence.models import Skill

class SQLAlchemySkillRepository(SkillRepository):
    """SQLAlchemy implementation of SkillRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def create(self, skill_data: Dict[str, Any]) -> Skill:
        skill = Skill(**skill_data)
        self.session.add(skill)
        self.session.commit()
        self.session.refresh(skill)
        return skill
        
    def get_by_id(self, skill_id: uuid.UUID) -> Optional[Skill]:
        return self.session.get(Skill, skill_id)
        
    def find_by_category(self, category: str) -> List[Skill]:
        return self.session.execute(
            select(Skill).where(Skill.category == category)
        ).scalars().all()
        
    def search(self, query: str) -> List[Skill]:
        return self.session.execute(
            select(Skill).where(Skill.name.ilike(f"%{query}%"))
        ).scalars().all()
        
    def list_all(self) -> List[Skill]:
        return self.session.execute(select(Skill)).scalars().all()
