# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import pytest
from ai_org_engine.runtime.execution_runtime import ExecutionRuntime
from ai_org_engine.runtime.execution_context import ExecutionState

def test_create_execution_context():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    assert ctx.organization_id == "org-1"
    assert ctx.project_id == "proj-1"
    assert ctx.state == ExecutionState.INITIALIZING
    status = runtime.get_status(ctx.id)
    assert status['state'] == ExecutionState.INITIALIZING.value

def test_start_execution():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    runtime.start(ctx.id)
    assert ctx.state == ExecutionState.RUNNING
    status = runtime.get_status(ctx.id)
    assert status['state'] == ExecutionState.RUNNING.value

def test_pause_execution_creates_checkpoint():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    runtime.start(ctx.id)
    
    runtime.assign_task(ctx.id, "task-1")
    
    checkpoint = runtime.pause(ctx.id, reason="maintenance")
    assert ctx.state == ExecutionState.PAUSED
    assert checkpoint.reason == "maintenance"
    assert "task-1" in checkpoint.state_snapshot["active_tasks"]
    assert len(ctx.checkpoints) == 1

def test_cannot_pause_if_not_running():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    
    with pytest.raises(ValueError, match="Cannot pause from state"):
        runtime.pause(ctx.id)

def test_resume_execution():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    runtime.start(ctx.id)
    runtime.pause(ctx.id)
    assert ctx.state == ExecutionState.PAUSED
    
    runtime.resume(ctx.id)
    assert ctx.state == ExecutionState.RUNNING

def test_assign_complete_block_tasks():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    runtime.start(ctx.id)
    
    runtime.assign_task(ctx.id, "task-1")
    assert "task-1" in ctx.active_tasks
    
    runtime.complete_task(ctx.id, "task-1")
    assert "task-1" not in ctx.active_tasks
    assert "task-1" in ctx.completed_tasks
    
    runtime.assign_task(ctx.id, "task-2")
    runtime.block_task(ctx.id, "task-2", reason="Waiting for API")
    assert "task-2" not in ctx.active_tasks
    assert "task-2" in ctx.blocked_tasks

def test_get_status_counts():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    runtime.start(ctx.id)
    
    runtime.assign_task(ctx.id, "task-1")
    runtime.complete_task(ctx.id, "task-1")
    runtime.assign_task(ctx.id, "task-2")
    runtime.block_task(ctx.id, "task-2", reason="blocked")
    runtime.assign_task(ctx.id, "task-3")
    
    status = runtime.get_status(ctx.id)
    assert status['active_tasks'] == 1
    assert status['completed_tasks'] == 1
    assert status['blocked_tasks'] == 1

def test_get_event_log_order():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    runtime.start(ctx.id)
    runtime.assign_task(ctx.id, "task-1")
    runtime.complete_task(ctx.id, "task-1")
    
    logs = runtime.get_event_log(ctx.id)
    assert len(logs) == 3
    assert logs[0].event_type == 'execution_started'
    assert logs[1].event_type == 'task_started'
    assert logs[2].event_type == 'task_completed'

def test_restore_from_checkpoint():
    runtime = ExecutionRuntime()
    ctx = runtime.create_execution("org-1", "proj-1")
    runtime.start(ctx.id)
    runtime.assign_task(ctx.id, "task-1")
    
    checkpoint = runtime.pause(ctx.id)
    
    # modify state
    runtime.resume(ctx.id)
    runtime.complete_task(ctx.id, "task-1")
    
    # restore
    ctx.restore_from_checkpoint(checkpoint)
    assert ctx.state == ExecutionState.PAUSED
    assert "task-1" in ctx.active_tasks
    assert "task-1" not in ctx.completed_tasks
