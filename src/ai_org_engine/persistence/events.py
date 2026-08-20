# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Event Bus for organization lifecycle events."""

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional
from enum import Enum
import uuid
from datetime import datetime, timezone


class EventType(Enum):
    """Types of events in the organization lifecycle."""
    PROJECT_CREATED = "PROJECT_CREATED"
    TEAM_FORMED = "TEAM_FORMED"
    DISCUSSION_STARTED = "DISCUSSION_STARTED"
    DECISION_MADE = "DECISION_MADE"
    TASK_ASSIGNED = "TASK_ASSIGNED"
    TASK_COMPLETED = "TASK_COMPLETED"
    ROLE_ASSIGNED = "ROLE_ASSIGNED"
    ESCALATION_TRIGGERED = "ESCALATION_TRIGGERED"
    AUTHORITY_RESOLVED = "AUTHORITY_RESOLVED"
    VETO_EXERCISED = "VETO_EXERCISED"


@dataclass
class Event:
    """A typed event in the organization lifecycle."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    event_type: EventType = EventType.PROJECT_CREATED
    source: str = ""
    data: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    project_id: Optional[str] = None


class EventBus:
    """Event bus supporting both typed EventType-based and legacy string-key APIs."""
    
    def __init__(self):
        self._handlers: Dict[Any, List[Callable]] = {}  # key: EventType or str
        self._history: List[Event] = []
    
    def subscribe(self, key, handler: Callable) -> None:
        """Subscribe a handler. key can be EventType or a string topic."""
        if key not in self._handlers:
            self._handlers[key] = []
        self._handlers[key].append(handler)
    
    def unsubscribe(self, key, handler: Callable) -> None:
        """Unsubscribe a handler."""
        if key in self._handlers:
            self._handlers[key] = [h for h in self._handlers[key] if h is not handler]
    
    async def publish(self, event_or_key, data=None) -> None:
        """Publish an event. Accepts either an Event object or (string_key, data) args."""
        if isinstance(event_or_key, Event):
            event = event_or_key
            self._history.append(event)
            handlers = self._handlers.get(event.event_type, [])
            for handler in handlers:
                if asyncio.iscoroutinefunction(handler):
                    await handler(event)
                else:
                    handler(event)
        else:
            # Legacy string-key API: publish(topic, data)
            key = event_or_key
            handlers = self._handlers.get(key, [])
            for handler in handlers:
                if asyncio.iscoroutinefunction(handler):
                    await handler(data)
                else:
                    handler(data)
    
    def publish_sync(self, key, data=None) -> None:
        """Synchronous publish for non-async contexts."""
        handlers = self._handlers.get(key, [])
        for handler in handlers:
            handler(data)
    
    def get_history(self, event_type: Optional[EventType] = None) -> List[Event]:
        """Get event history, optionally filtered by type."""
        if event_type:
            return [e for e in self._history if e.event_type == event_type]
        return list(self._history)


import asyncio
