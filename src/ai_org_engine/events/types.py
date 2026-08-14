# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
Typed organizational events.
"""
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional

@dataclass
class OrgEvent:
    """Base class for all organizational events."""
    event_id: uuid.UUID = field(default_factory=uuid.uuid4)
    event_type: str = field(init=False)
    timestamp: datetime = field(default_factory=datetime.utcnow)
    source: str = "system"
    payload: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        self.event_type = self.__class__.__name__

@dataclass
class OrganizationInitialized(OrgEvent):
    pass

@dataclass
class ProjectCreated(OrgEvent):
    pass

@dataclass
class ProjectCompleted(OrgEvent):
    pass

@dataclass
class ProjectFailed(OrgEvent):
    pass

@dataclass
class RoleActivated(OrgEvent):
    pass

@dataclass
class RoleDeactivated(OrgEvent):
    pass

@dataclass
class RoleGenerated(OrgEvent):
    pass

@dataclass
class RoleValidated(OrgEvent):
    pass

@dataclass
class RoleRegistered(OrgEvent):
    pass

@dataclass
class CapabilityAnalyzed(OrgEvent):
    pass

@dataclass
class CapabilityGapFound(OrgEvent):
    pass

@dataclass
class CapabilityResolved(OrgEvent):
    pass

@dataclass
class TeamFormed(OrgEvent):
    pass

@dataclass
class TeamModified(OrgEvent):
    pass

@dataclass
class TeamDisbanded(OrgEvent):
    pass

@dataclass
class DiscussionStarted(OrgEvent):
    pass

@dataclass
class PositionSubmitted(OrgEvent):
    pass

@dataclass
class ChallengeRaised(OrgEvent):
    pass

@dataclass
class SupportGiven(OrgEvent):
    pass

@dataclass
class QuestionAsked(OrgEvent):
    pass

@dataclass
class ReviewCompleted(OrgEvent):
    pass

@dataclass
class DecisionProposed(OrgEvent):
    pass

@dataclass
class DecisionApproved(OrgEvent):
    pass

@dataclass
class DecisionRejected(OrgEvent):
    pass

@dataclass
class PermissionChecked(OrgEvent):
    pass

@dataclass
class ApprovalRequested(OrgEvent):
    pass

@dataclass
class ApprovalGranted(OrgEvent):
    pass

@dataclass
class ApprovalDenied(OrgEvent):
    pass

@dataclass
class EscalationTriggered(OrgEvent):
    pass

@dataclass
class EscalationResolved(OrgEvent):
    pass

@dataclass
class AuditLogged(OrgEvent):
    pass

@dataclass
class TaskCreated(OrgEvent):
    pass

@dataclass
class TaskAssigned(OrgEvent):
    pass

@dataclass
class TaskStarted(OrgEvent):
    pass

@dataclass
class TaskBlocked(OrgEvent):
    pass

@dataclass
class TaskUnblocked(OrgEvent):
    pass

@dataclass
class TaskCompleted(OrgEvent):
    pass

@dataclass
class TaskFailed(OrgEvent):
    pass

@dataclass
class WorkStarted(OrgEvent):
    pass

@dataclass
class WorkProgress(OrgEvent):
    pass

@dataclass
class ReviewRequested(OrgEvent):
    pass

@dataclass
class DeliverableCompleted(OrgEvent):
    pass

@dataclass
class DeliverableRejected(OrgEvent):
    pass

@dataclass
class DeliverableApproved(OrgEvent):
    pass
