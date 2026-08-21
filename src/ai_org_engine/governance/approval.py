# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
import uuid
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
    quorum_percentage: float = 1.0  # Default 100% required

@dataclass
class ApprovalResult:
    success: bool
    message: str
    request: Optional[ApprovalRequest] = None

class ApprovalEngine:
    def __init__(self) -> None:
        self.requests: dict = {}
        
    def request_approval(self, action: str, requester: Any, context: Any, required_approvers: List[str] = None, quorum_percentage: float = 1.0) -> ApprovalRequest:
        req = ApprovalRequest(
            id=str(uuid.uuid4()),
            action=action,
            requester_role_id=getattr(requester, 'id', 'unknown'),
            required_approvers=required_approvers or [],
            current_approvals=[],
            status='PENDING',
            created_at=datetime.now(timezone.utc),
            quorum_percentage=quorum_percentage
        )
        self.requests[req.id] = req
        return req
        
    def approve(self, request_id: str, approver: Any) -> ApprovalResult:
        if request_id not in self.requests:
            return ApprovalResult(success=False, message='Not found')
            
        req = self.requests[request_id]
        if req.status != 'PENDING':
            return ApprovalResult(success=False, message=f'Request is already {req.status}')
            
        approver_id = getattr(approver, 'id', 'unknown')
        if approver_id not in req.current_approvals:
            req.current_approvals.append(approver_id)
            
        # Check quorum after approval
        quorum = self.check_quorum(request_id)
        if quorum == QuorumStatus.REACHED:
            req.status = 'APPROVED'
            
        return ApprovalResult(success=True, message='Approved', request=req)
        
    def reject(self, request_id: str, rejector: Any, reason: str) -> ApprovalResult:
        if request_id not in self.requests:
            return ApprovalResult(success=False, message='Not found')
            
        req = self.requests[request_id]
        if req.status != 'PENDING':
            return ApprovalResult(success=False, message=f'Request is already {req.status}')
            
        req.status = 'REJECTED'
        return ApprovalResult(success=True, message=f'Rejected: {reason}', request=req)
        
    def check_quorum(self, request_id: str) -> QuorumStatus:
        if request_id not in self.requests:
            return QuorumStatus.FAILED
            
        req = self.requests[request_id]
        
        if req.status == 'APPROVED':
            return QuorumStatus.REACHED
        if req.status == 'REJECTED':
            return QuorumStatus.FAILED
            
        if not req.required_approvers:
            # If no approvers required, it's automatically reached
            return QuorumStatus.REACHED
            
        # Calculate valid approvals (only from required approvers)
        valid_approvals = [a for a in req.current_approvals if a in req.required_approvers]
        approval_ratio = len(valid_approvals) / len(req.required_approvers)
        
        if approval_ratio >= req.quorum_percentage:
            return QuorumStatus.REACHED
            
        return QuorumStatus.PENDING
        
    def get_pending_approvals(self, approver_role_id: str) -> List[ApprovalRequest]:
        return [r for r in self.requests.values() if r.status == 'PENDING' and approver_role_id in r.required_approvers]
        
    def auto_approve_if_policy_allows(self, action: str, context: Any) -> Optional[ApprovalResult]:
        # Future: Integrate with PolicyEngine to check if action bypasses manual approval
        return None
