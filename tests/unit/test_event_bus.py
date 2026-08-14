# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest

def test_subscribe_publish_unsubscribe(event_bus):
    received = []
    
    def handler(event):
        received.append(event)
        
    event_bus.subscribe('test_topic', handler)
    event_bus.publish('test_topic', {'data': 'test_data'})
    
    assert len(received) == 1
    assert received[0] == {'data': 'test_data'}
    
    event_bus.unsubscribe('test_topic', handler)
    event_bus.publish('test_topic', {'data': 'test_data_2'})
    
    assert len(received) == 1
