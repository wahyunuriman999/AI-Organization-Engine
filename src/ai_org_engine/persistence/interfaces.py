# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from uuid import UUID

class RoleRepository(ABC):
    """Abstract interface for Role persistence."""
    
    @abstractmethod
    def create(self, role_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def get_by_id(self, role_id: UUID) -> Optional[Any]:
        pass
        
    @abstractmethod
    def find_by_capability(self, capability: str) -> List[Any]:
        pass
        
    @abstractmethod
    def search(self, query: str) -> List[Any]:
        pass
        
    @abstractmethod
    def update(self, role_id: UUID, role_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def delete(self, role_id: UUID) -> bool:
        pass
        
    @abstractmethod
    def list_all(self) -> List[Any]:
        pass
        
    @abstractmethod
    def update_lifecycle_status(self, role_id: UUID, status: str) -> Any:
        pass

class SkillRepository(ABC):
    """Abstract interface for Skill persistence."""
    
    @abstractmethod
    def create(self, skill_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def get_by_id(self, skill_id: UUID) -> Optional[Any]:
        pass
        
    @abstractmethod
    def find_by_category(self, category: str) -> List[Any]:
        pass
        
    @abstractmethod
    def search(self, query: str) -> List[Any]:
        pass
        
    @abstractmethod
    def list_all(self) -> List[Any]:
        pass

class ProjectRepository(ABC):
    """Abstract interface for Project persistence."""
    
    @abstractmethod
    def create(self, project_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def get_by_id(self, project_id: UUID) -> Optional[Any]:
        pass
        
    @abstractmethod
    def update_status(self, project_id: UUID, status: str) -> Any:
        pass
        
    @abstractmethod
    def get_active(self) -> List[Any]:
        pass
        
    @abstractmethod
    def list_all(self) -> List[Any]:
        pass

class DiscussionRepository(ABC):
    """Abstract interface for Discussion persistence."""
    
    @abstractmethod
    def create_session(self, session_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def add_message(self, message_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def get_thread(self, discussion_id: UUID) -> List[Any]:
        pass
        
    @abstractmethod
    def get_by_project(self, project_id: UUID) -> List[Any]:
        pass

class DecisionRepository(ABC):
    """Abstract interface for Decision persistence."""
    
    @abstractmethod
    def record(self, decision_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def find_by_topic(self, topic: str) -> List[Any]:
        pass
        
    @abstractmethod
    def get_related(self, decision_id: UUID) -> List[Any]:
        pass
        
    @abstractmethod
    def list_all(self) -> List[Any]:
        pass

class TaskRepository(ABC):
    """Abstract interface for Task persistence."""
    
    @abstractmethod
    def create(self, task_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def get_by_id(self, task_id: UUID) -> Optional[Any]:
        pass
        
    @abstractmethod
    def update_status(self, task_id: UUID, status: str) -> Any:
        pass
        
    @abstractmethod
    def get_by_project(self, project_id: UUID) -> List[Any]:
        pass
        
    @abstractmethod
    def get_by_assignee(self, role_id: UUID) -> List[Any]:
        pass

class MemoryRepository(ABC):
    """Abstract interface for Memory persistence."""
    
    @abstractmethod
    def store(self, memory_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def query(self, search_query: str) -> List[Any]:
        pass
        
    @abstractmethod
    def get_by_type(self, memory_type: str) -> List[Any]:
        pass
        
    @abstractmethod
    def get_by_project(self, project_id: UUID) -> List[Any]:
        pass

class AuditRepository(ABC):
    """Abstract interface for Audit logging persistence."""
    
    @abstractmethod
    def log_event(self, log_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def get_trail(self, start_time: Any, end_time: Any) -> List[Any]:
        pass
        
    @abstractmethod
    def get_by_entity(self, entity_type: str, entity_id: str) -> List[Any]:
        pass

class EventRepository(ABC):
    """Abstract interface for Event bus persistence."""
    
    @abstractmethod
    def store(self, event_data: Dict[str, Any]) -> Any:
        pass
        
    @abstractmethod
    def get_by_type(self, event_type: str) -> List[Any]:
        pass
        
    @abstractmethod
    def get_recent(self, limit: int = 100) -> List[Any]:
        pass
        
    @abstractmethod
    def replay(self, from_timestamp: Any) -> List[Any]:
        pass
