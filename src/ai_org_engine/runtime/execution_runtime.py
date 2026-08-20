# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from datetime import datetime, timezone
import uuid
from .execution_context import ExecutionContext, ExecutionCheckpoint

@dataclass
class RuntimeEvent:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ''
    event_type: str = ''  # 'task_started', 'task_completed', 'task_blocked', 'role_added', 'role_removed'
    payload: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

class ExecutionRuntime:
    """P6: Organization Execution Runtime.
    Supports: start, pause, resume, task lifecycle, restructuring.
    """
    
    def __init__(self, event_bus=None):
        self._contexts: Dict[str, ExecutionContext] = {}
        self._event_log: List[RuntimeEvent] = []
        self.event_bus = event_bus
    
    def create_execution(self, organization_id: str, project_id: str) -> ExecutionContext:
        ctx = ExecutionContext(organization_id=organization_id, project_id=project_id)
        self._contexts[ctx.id] = ctx
        return ctx
    
    def start(self, execution_id: str) -> None:
        ctx = self._get(execution_id)
        ctx.start()
        self._log(execution_id, 'execution_started', {})
    
    def pause(self, execution_id: str, reason: str = '') -> ExecutionCheckpoint:
        ctx = self._get(execution_id)
        checkpoint = ctx.pause(reason)
        self._log(execution_id, 'execution_paused', {'reason': reason})
        return checkpoint
    
    def resume(self, execution_id: str) -> None:
        ctx = self._get(execution_id)
        ctx.resume()
        self._log(execution_id, 'execution_resumed', {})
    
    def assign_task(self, execution_id: str, task_id: str) -> None:
        ctx = self._get(execution_id)
        if task_id not in ctx.active_tasks:
            ctx.active_tasks.append(task_id)
        self._log(execution_id, 'task_started', {'task_id': task_id})
    
    def complete_task(self, execution_id: str, task_id: str) -> None:
        ctx = self._get(execution_id)
        if task_id in ctx.active_tasks:
            ctx.active_tasks.remove(task_id)
        if task_id not in ctx.completed_tasks:
            ctx.completed_tasks.append(task_id)
        self._log(execution_id, 'task_completed', {'task_id': task_id})
    
    def block_task(self, execution_id: str, task_id: str, reason: str) -> None:
        ctx = self._get(execution_id)
        if task_id in ctx.active_tasks:
            ctx.active_tasks.remove(task_id)
        if task_id not in ctx.blocked_tasks:
            ctx.blocked_tasks.append(task_id)
        self._log(execution_id, 'task_blocked', {'task_id': task_id, 'reason': reason})
    
    def get_status(self, execution_id: str) -> Dict:
        ctx = self._get(execution_id)
        return {
            'execution_id': ctx.id,
            'state': ctx.state.value,
            'active_tasks': len(ctx.active_tasks),
            'completed_tasks': len(ctx.completed_tasks),
            'blocked_tasks': len(ctx.blocked_tasks),
            'checkpoints': len(ctx.checkpoints),
        }
    
    def get_event_log(self, execution_id: str) -> List[RuntimeEvent]:
        return [e for e in self._event_log if e.execution_id == execution_id]
    
    def _get(self, execution_id: str) -> ExecutionContext:
        ctx = self._contexts.get(execution_id)
        if not ctx:
            raise KeyError(f'No execution context: {execution_id}')
        return ctx
    
    def _log(self, execution_id: str, event_type: str, payload: Dict) -> None:
        self._event_log.append(RuntimeEvent(
            execution_id=execution_id,
            event_type=event_type,
            payload=payload
        ))
