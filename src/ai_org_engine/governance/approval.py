# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import List, Any, Optional
from enum import Enum

class QuorumStatus(Enum):
    PENDING = 'pending'
    REACHED = 'reached'
    FAILED = 'failed'

@dataclass
class ApprovalRequest:
    id: str
    action: str
    requester_role_id: str
    required_approvers: List[str]
    current_approvals: List[str]
    status: str
    created_at: datetime

@dataclass
class ApprovalResult:
    success: bool
    message: str
    request: Optional[ApprovalRequest] = None

class ApprovalEngine:
    def __init__(self) -> None:
        self.requests: dict = {}
        
    def request_approval(self, action: str, requester: Any, context: Any) -> ApprovalRequest:
        req = ApprovalRequest(
            id='req_123',
            action=action,
            requester_role_id=getattr(requester, 'id', 'unknown'),
            required_approvers=[],
            current_approvals=[],
            status='PENDING',
            created_at=datetime.now(timezone.utc)
        )
        self.requests[req.id] = req
        return req
        
    def approve(self, request_id: str, approver: Any) -> ApprovalResult:
        if request_id in self.requests:
            req = self.requests[request_id]
            req.current_approvals.append(getattr(approver, 'id', 'unknown'))
            req.status = 'APPROVED'
            return ApprovalResult(success=True, message='Approved', request=req)
        return ApprovalResult(success=False, message='Not found')
        
    def reject(self, request_id: str, rejector: Any, reason: str) -> ApprovalResult:
        if request_id in self.requests:
            req = self.requests[request_id]
            req.status = 'REJECTED'
            return ApprovalResult(success=True, message=f'Rejected: {reason}', request=req)
        return ApprovalResult(success=False, message='Not found')
        
    def check_quorum(self, request_id: str) -> QuorumStatus:
        if request_id not in self.requests:
            return QuorumStatus.FAILED
        req = self.requests[request_id]
        if req.status == 'APPROVED':
            return QuorumStatus.REACHED
        if req.status == 'REJECTED':
            return QuorumStatus.FAILED
        return QuorumStatus.PENDING
        
    def get_pending_approvals(self, approver_role_id: str) -> List[ApprovalRequest]:
        return [r for r in self.requests.values() if r.status == 'PENDING' and approver_role_id in r.required_approvers]
        
    def auto_approve_if_policy_allows(self, action: str, context: Any) -> Optional[ApprovalResult]:
        return None
