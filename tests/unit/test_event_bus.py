# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest
import asyncio
from ai_org_engine.persistence.events import EventBus, Event, EventType


def test_subscribe_publish_unsubscribe(event_bus):
    """Test string-key API: subscribe, publish_sync, unsubscribe."""
    received = []
    
    def handler(data):
        received.append(data)
    
    event_bus.subscribe('test_topic', handler)
    event_bus.publish_sync('test_topic', {'data': 'test_data'})
    
    assert len(received) == 1
    assert received[0] == {'data': 'test_data'}
    
    event_bus.unsubscribe('test_topic', handler)
    event_bus.publish_sync('test_topic', {'data': 'test_data_2'})
    
    assert len(received) == 1  # Still 1 after unsubscribe


@pytest.mark.asyncio
async def test_typed_event_publish():
    """Test typed EventType API."""
    bus = EventBus()
    received = []
    
    def handler(event):
        received.append(event)
    
    bus.subscribe(EventType.TEAM_FORMED, handler)
    event = Event(event_type=EventType.TEAM_FORMED, source='test')
    await bus.publish(event)
    
    assert len(received) == 1
    assert received[0].event_type == EventType.TEAM_FORMED
    assert bus.get_history(EventType.TEAM_FORMED)[0] == event
