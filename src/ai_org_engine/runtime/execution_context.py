# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from enum import Enum
import uuid
from datetime import datetime, timezone

class ExecutionState(Enum):
    INITIALIZING = 'INITIALIZING'
    RUNNING = 'RUNNING'
    PAUSED = 'PAUSED'
    RESTRUCTURING = 'RESTRUCTURING'
    COMPLETED = 'COMPLETED'
    FAILED = 'FAILED'

@dataclass
class ExecutionCheckpoint:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ''
    state_snapshot: Dict[str, Any] = field(default_factory=dict)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    reason: str = ''

@dataclass
class ExecutionContext:
    """Tracks the live state of an organization's execution."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    organization_id: str = ''
    project_id: str = ''
    state: ExecutionState = ExecutionState.INITIALIZING
    active_tasks: List[str] = field(default_factory=list)
    completed_tasks: List[str] = field(default_factory=list)
    blocked_tasks: List[str] = field(default_factory=list)
    checkpoints: List[ExecutionCheckpoint] = field(default_factory=list)
    started_at: Optional[str] = None
    paused_at: Optional[str] = None
    completed_at: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def pause(self, reason: str = '') -> ExecutionCheckpoint:
        """Pause execution and save checkpoint."""
        if self.state not in [ExecutionState.RUNNING]:
            raise ValueError(f'Cannot pause from state: {self.state}')
        self.state = ExecutionState.PAUSED
        self.paused_at = datetime.now(timezone.utc).isoformat()
        checkpoint = ExecutionCheckpoint(
            execution_id=self.id,
            state_snapshot={
                'active_tasks': list(self.active_tasks),
                'completed_tasks': list(self.completed_tasks),
                'blocked_tasks': list(self.blocked_tasks),
            },
            reason=reason
        )
        self.checkpoints.append(checkpoint)
        return checkpoint
    
    def resume(self) -> None:
        """Resume from PAUSED state."""
        if self.state != ExecutionState.PAUSED:
            raise ValueError(f'Cannot resume from state: {self.state}')
        self.state = ExecutionState.RUNNING
        self.paused_at = None
    
    def start(self) -> None:
        if self.state != ExecutionState.INITIALIZING:
            raise ValueError('Can only start from INITIALIZING')
        self.state = ExecutionState.RUNNING
        self.started_at = datetime.now(timezone.utc).isoformat()
    
    def complete(self) -> None:
        self.state = ExecutionState.COMPLETED
        self.completed_at = datetime.now(timezone.utc).isoformat()
    
    def mark_restructuring(self) -> None:
        if self.state == ExecutionState.RUNNING:
            self.state = ExecutionState.RESTRUCTURING
    
    def restore_from_checkpoint(self, checkpoint: ExecutionCheckpoint) -> None:
        """Restore state from a checkpoint."""
        snap = checkpoint.state_snapshot
        self.active_tasks = snap.get('active_tasks', [])
        self.completed_tasks = snap.get('completed_tasks', [])
        self.blocked_tasks = snap.get('blocked_tasks', [])
        self.state = ExecutionState.PAUSED
