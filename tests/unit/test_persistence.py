# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""
Real SQLite persistence integration tests.
Opens an actual in-memory SQLite database, creates all tables,
and verifies round-trip data for every major SQLAlchemy model.

These tests DO NOT use mocks — they prove the ORM schema actually works.
"""
import uuid
import pytest
from datetime import datetime, timezone
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from ai_org_engine.persistence.models import (
    Base, Role, Skill, Project, Team, TeamMember,
    Discussion, DiscussionMessage, Decision, Task,
    MemoryEntry, AuditLog, Event,
    RoleLifecycleStatus, ProjectStatus, ProjectComplexity, ProjectRiskLevel,
    DiscussionStatus, MessageType, TaskStatus, MemoryType, AuthorityType,
)
from ai_org_engine.persistence.database import get_engine, get_session_factory, init_db


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def engine():
    """Create a real SQLite in-memory engine and initialize all tables."""
    eng = get_engine("sqlite:///:memory:")
    init_db(eng)
    yield eng
    eng.dispose()


@pytest.fixture
def session(engine):
    """Provide a transactional session that rolls back after each test."""
    factory = get_session_factory(engine)
    sess = factory()
    yield sess
    sess.rollback()
    sess.close()


# ---------------------------------------------------------------------------
# Helper factories
# ---------------------------------------------------------------------------

def _make_role(**overrides) -> Role:
    defaults = dict(
        id=uuid.uuid4(),
        title="Backend Engineer",
        department="Engineering",
        level="SENIOR",
        capabilities=["api_development", "testing"],
        skills=["skill.engineering.python.core"],
        domain_authority=["engineering"],
        hierarchical_level=4,
        personality_traits={"analytical": 0.9},
        system_prompt_template="You are a backend engineer.",
        lifecycle_status=RoleLifecycleStatus.ACTIVE,
        is_generated=False,
    )
    defaults.update(overrides)
    return Role(**defaults)


def _make_skill(**overrides) -> Skill:
    defaults = dict(
        id=uuid.uuid4(),
        name="Python Core",
        category="Engineering",
        capabilities_provided=["api_development"],
        prerequisite_skills=[],
        proficiency_levels={"1": "Beginner", "5": "Expert"},
        common_roles=["backend_engineer"],
        domain="engineering",
    )
    defaults.update(overrides)
    return Skill(**defaults)


def _make_project(team_id=None, **overrides) -> Project:
    defaults = dict(
        id=uuid.uuid4(),
        name="Test Project",
        objective="Build a test system",
        status=ProjectStatus.INTAKE,
        complexity=ProjectComplexity.MEDIUM,
        risk_level=ProjectRiskLevel.MEDIUM,
        team_id=team_id,
    )
    defaults.update(overrides)
    return Project(**defaults)


def _make_team(project_id=None, **overrides) -> Team:
    defaults = dict(
        id=uuid.uuid4(),
        project_id=project_id,
        name="Core Team",
    )
    defaults.update(overrides)
    return Team(**defaults)


# ---------------------------------------------------------------------------
# Tests — Role
# ---------------------------------------------------------------------------

def test_role_create_and_retrieve(session: Session):
    """Round-trip: insert Role, retrieve by PK, verify fields."""
    role = _make_role()
    session.add(role)
    session.flush()

    retrieved = session.get(Role, role.id)
    assert retrieved is not None
    assert retrieved.title == "Backend Engineer"
    assert retrieved.department == "Engineering"
    assert retrieved.lifecycle_status == RoleLifecycleStatus.ACTIVE
    assert "api_development" in retrieved.capabilities


def test_role_update_lifecycle(session: Session):
    """Update lifecycle_status and verify persistence."""
    role = _make_role(lifecycle_status=RoleLifecycleStatus.PROPOSED)
    session.add(role)
    session.flush()

    role.lifecycle_status = RoleLifecycleStatus.APPROVED
    session.flush()

    retrieved = session.get(Role, role.id)
    assert retrieved.lifecycle_status == RoleLifecycleStatus.APPROVED


def test_multiple_roles_query(session: Session):
    """Insert multiple roles and query by department."""
    from sqlalchemy import select
    roles = [
        _make_role(title="Engineer A", department="Engineering"),
        _make_role(title="Engineer B", department="Engineering"),
        _make_role(title="Designer", department="Design"),
    ]
    session.add_all(roles)
    session.flush()

    stmt = select(Role).where(Role.department == "Engineering")
    eng_roles = session.execute(stmt).scalars().all()
    assert len(eng_roles) >= 2


# ---------------------------------------------------------------------------
# Tests — Skill
# ---------------------------------------------------------------------------

def test_skill_create_and_retrieve(session: Session):
    """Round-trip: insert Skill, retrieve by PK, verify fields."""
    skill = _make_skill()
    session.add(skill)
    session.flush()

    retrieved = session.get(Skill, skill.id)
    assert retrieved is not None
    assert retrieved.name == "Python Core"
    assert retrieved.category == "Engineering"
    assert "api_development" in retrieved.capabilities_provided


# ---------------------------------------------------------------------------
# Tests — Project + Team (FK relationship)
# ---------------------------------------------------------------------------

def test_project_team_relationship(session: Session):
    """Create Team, then Project referencing Team — verify FK integrity."""
    team = _make_team()
    session.add(team)
    session.flush()

    project = _make_project(team_id=team.id)
    session.add(project)
    session.flush()

    retrieved_project = session.get(Project, project.id)
    assert retrieved_project is not None
    assert retrieved_project.team_id == team.id
    assert retrieved_project.status == ProjectStatus.INTAKE


def test_project_status_update(session: Session):
    """Update project status and verify round-trip."""
    project = _make_project()
    session.add(project)
    session.flush()

    project.status = ProjectStatus.EXECUTING
    session.flush()

    retrieved = session.get(Project, project.id)
    assert retrieved.status == ProjectStatus.EXECUTING


# ---------------------------------------------------------------------------
# Tests — Discussion + Messages
# ---------------------------------------------------------------------------

def test_discussion_and_messages(session: Session):
    """Insert Discussion and DiscussionMessage with FK to a role."""
    role = _make_role()
    project = _make_project()
    session.add_all([role, project])
    session.flush()

    discussion = Discussion(
        id=uuid.uuid4(),
        project_id=project.id,
        topic="Architecture decision",
        status=DiscussionStatus.OPEN,
    )
    session.add(discussion)
    session.flush()

    msg = DiscussionMessage(
        id=uuid.uuid4(),
        discussion_id=discussion.id,
        role_id=role.id,
        message_type=MessageType.PROPOSAL,
        content="I propose we use microservices.",
    )
    session.add(msg)
    session.flush()

    retrieved_discussion = session.get(Discussion, discussion.id)
    retrieved_msg = session.get(DiscussionMessage, msg.id)

    assert retrieved_discussion.topic == "Architecture decision"
    assert retrieved_discussion.status == DiscussionStatus.OPEN
    assert retrieved_msg.content == "I propose we use microservices."
    assert retrieved_msg.message_type == MessageType.PROPOSAL


# ---------------------------------------------------------------------------
# Tests — Decision
# ---------------------------------------------------------------------------

def test_decision_roundtrip(session: Session):
    """Create and retrieve a Decision record."""
    role = _make_role()
    project = _make_project()
    session.add_all([role, project])
    session.flush()

    decision = Decision(
        id=uuid.uuid4(),
        project_id=project.id,
        topic="Database choice",
        decision_text="Use PostgreSQL",
        rationale="Proven reliability at scale",
        alternatives_considered={"mysql": "rejected", "sqlite": "dev-only"},
        decided_by=role.id,
        authority_type=AuthorityType.DOMAIN,
        confidence=0.92,
    )
    session.add(decision)
    session.flush()

    retrieved = session.get(Decision, decision.id)
    assert retrieved.decision_text == "Use PostgreSQL"
    assert retrieved.authority_type == AuthorityType.DOMAIN
    assert abs(retrieved.confidence - 0.92) < 0.001


# ---------------------------------------------------------------------------
# Tests — Task
# ---------------------------------------------------------------------------

def test_task_roundtrip(session: Session):
    """Create and retrieve a Task record."""
    project = _make_project()
    session.add(project)
    session.flush()

    task = Task(
        id=uuid.uuid4(),
        project_id=project.id,
        title="Set up CI/CD pipeline",
        description="Configure GitHub Actions with pytest + coverage",
        status=TaskStatus.TODO,
        priority=1,
        depends_on=[],
        deliverable_type="infrastructure",
    )
    session.add(task)
    session.flush()

    retrieved = session.get(Task, task.id)
    assert retrieved.title == "Set up CI/CD pipeline"
    assert retrieved.status == TaskStatus.TODO
    assert retrieved.priority == 1


def test_task_completion(session: Session):
    """Mark task as done and set completed_at."""
    project = _make_project()
    session.add(project)
    session.flush()

    task = Task(
        id=uuid.uuid4(),
        project_id=project.id,
        title="Write tests",
        description="Write real integration tests",
        status=TaskStatus.TODO,
        priority=2,
        depends_on=[],
        deliverable_type="tests",
    )
    session.add(task)
    session.flush()

    task.status = TaskStatus.DONE
    task.completed_at = datetime.now(timezone.utc)
    session.flush()

    retrieved = session.get(Task, task.id)
    assert retrieved.status == TaskStatus.DONE
    assert retrieved.completed_at is not None


# ---------------------------------------------------------------------------
# Tests — MemoryEntry
# ---------------------------------------------------------------------------

def test_memory_entry_roundtrip(session: Session):
    """Create and retrieve a MemoryEntry for all 7 DB-side memory types."""
    from sqlalchemy import select

    entries = []
    for mtype in MemoryType:
        entries.append(MemoryEntry(
            id=uuid.uuid4(),
            memory_type=mtype,
            content=f"Memory of type {mtype.value}",
            metadata_json={"source": "test"},
            relevance_score=0.8,
        ))
    session.add_all(entries)
    session.flush()

    for mtype in MemoryType:
        stmt = select(MemoryEntry).where(MemoryEntry.memory_type == mtype)
        found = session.execute(stmt).scalars().first()
        assert found is not None, f"No memory entry found for type {mtype}"
        assert mtype.value in found.content


# ---------------------------------------------------------------------------
# Tests — AuditLog
# ---------------------------------------------------------------------------

def test_audit_log_roundtrip(session: Session):
    """Create and retrieve an AuditLog entry."""
    log = AuditLog(
        id=uuid.uuid4(),
        entity_type="Role",
        entity_id=str(uuid.uuid4()),
        action="lifecycle_update",
        details={"from": "PROPOSED", "to": "APPROVED"},
        authority_type_used=AuthorityType.APPROVAL,
    )
    session.add(log)
    session.flush()

    retrieved = session.get(AuditLog, log.id)
    assert retrieved.action == "lifecycle_update"
    assert retrieved.authority_type_used == AuthorityType.APPROVAL
    assert retrieved.details["from"] == "PROPOSED"


# ---------------------------------------------------------------------------
# Tests — Event
# ---------------------------------------------------------------------------

def test_event_roundtrip(session: Session):
    """Create and retrieve an Event record."""
    event = Event(
        id=uuid.uuid4(),
        event_type="TEAM_FORMED",
        payload={"org_id": str(uuid.uuid4()), "role_count": 5},
        source="formation_engine",
    )
    session.add(event)
    session.flush()

    retrieved = session.get(Event, event.id)
    assert retrieved.event_type == "TEAM_FORMED"
    assert retrieved.payload["role_count"] == 5
    assert retrieved.source == "formation_engine"


# ---------------------------------------------------------------------------
# Tests — init_db idempotent
# ---------------------------------------------------------------------------

def test_init_db_is_idempotent(engine):
    """Calling init_db twice must not raise (tables already exist)."""
    init_db(engine)  # second call
    init_db(engine)  # third call — all safe


def test_database_module_functions():
    """get_engine, get_session_factory, init_db work end-to-end."""
    eng = get_engine("sqlite:///:memory:")
    init_db(eng)
    factory = get_session_factory(eng)
    sess = factory()
    assert sess is not None
    sess.close()
    eng.dispose()
