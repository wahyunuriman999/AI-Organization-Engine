# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Event bus implementation.
"""
from typing import Any, Callable, Dict, List
import asyncio

from ai_org_engine.events.types import OrgEvent
from ai_org_engine.persistence.interfaces import EventRepository

class EventBus:
    """In-process pub/sub event bus."""
    
    def __init__(self, event_repository: EventRepository = None):
        self._subscribers: Dict[str, List[Callable[[OrgEvent], Any]]] = {}
        self._event_repository = event_repository

    def subscribe(self, event_type: str, handler: Callable[[OrgEvent], Any]) -> None:
        """Subscribes a handler to a specific event type."""
        if event_type not in self._subscribers:
            self._subscribers[event_type] = []
        self._subscribers[event_type].append(handler)

    def unsubscribe(self, event_type: str, handler: Callable[[OrgEvent], Any]) -> None:
        """Unsubscribes a handler from a specific event type."""
        if event_type in self._subscribers and handler in self._subscribers[event_type]:
            self._subscribers[event_type].remove(handler)

    def publish(self, event: OrgEvent) -> None:
        """Dispatches an event synchronously to all subscribers."""
        if self._event_repository:
            self._event_repository.store({
                "id": event.event_id,
                "event_type": event.event_type,
                "payload": event.payload,
                "source": event.source,
                "created_at": event.timestamp
            })

        handlers = self._subscribers.get(event.event_type, [])
        for handler in handlers:
            handler(event)

    async def publish_async(self, event: OrgEvent) -> None:
        """Dispatches an event asynchronously to all subscribers."""
        if self._event_repository:
            self._event_repository.store({
                "id": event.event_id,
                "event_type": event.event_type,
                "payload": event.payload,
                "source": event.source,
                "created_at": event.timestamp
            })
            
        handlers = self._subscribers.get(event.event_type, [])
        tasks = []
        for handler in handlers:
            if asyncio.iscoroutinefunction(handler):
                tasks.append(handler(event))
            else:
                handler(event)
        
        if tasks:
            await asyncio.gather(*tasks)

    def get_subscribers(self, event_type: str) -> List[Callable[[OrgEvent], Any]]:
        """Returns a list of subscribers for a given event type."""
        return self._subscribers.get(event_type, [])
