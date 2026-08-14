# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Role repository implementation.
"""
import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from ai_org_engine.persistence.interfaces import RoleRepository
from ai_org_engine.persistence.models import Role, RoleLifecycleStatus

class SQLAlchemyRoleRepository(RoleRepository):
    """SQLAlchemy implementation of RoleRepository."""
    
    def __init__(self, session: Session):
        self.session = session
        
    def create(self, role_data: Dict[str, Any]) -> Role:
        # Convert string enum to actual enum if necessary
        if 'lifecycle_status' in role_data and isinstance(role_data['lifecycle_status'], str):
            role_data['lifecycle_status'] = RoleLifecycleStatus[role_data['lifecycle_status']]
            
        role = Role(**role_data)
        self.session.add(role)
        self.session.commit()
        self.session.refresh(role)
        return role
        
    def get_by_id(self, role_id: uuid.UUID) -> Optional[Role]:
        return self.session.get(Role, role_id)
        
    def find_by_capability(self, capability: str) -> List[Role]:
        # Implementation for JSON search depending on backend (e.g. SQLite json_extract)
        # Simplified query for now, usually requires dialect specific JSON operators
        return self.session.query(Role).all()
        
    def search(self, query: str) -> List[Role]:
        return self.session.execute(
            select(Role).where(Role.title.ilike(f"%{query}%"))
        ).scalars().all()
        
    def update(self, role_id: uuid.UUID, role_data: Dict[str, Any]) -> Optional[Role]:
        role = self.get_by_id(role_id)
        if role:
            for key, value in role_data.items():
                if key == 'lifecycle_status' and isinstance(value, str):
                    value = RoleLifecycleStatus[value]
                setattr(role, key, value)
            self.session.commit()
            self.session.refresh(role)
        return role
        
    def delete(self, role_id: uuid.UUID) -> bool:
        role = self.get_by_id(role_id)
        if role:
            self.session.delete(role)
            self.session.commit()
            return True
        return False
        
    def list_all(self) -> List[Role]:
        return self.session.execute(select(Role)).scalars().all()
        
    def update_lifecycle_status(self, role_id: uuid.UUID, status: str) -> Optional[Role]:
        return self.update(role_id, {"lifecycle_status": status})
