# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List, Any
from .provider import Message

class PromptEngine:
    def build_role_prompt(self, role: Any, project_context: str, discussion_history: str, relevant_decisions: str) -> List[Message]:
        sys_prompt = f"Role: {getattr(role, 'name', 'Unknown')}\nContext: {project_context}\nHistory: {discussion_history}\nDecisions: {relevant_decisions}"
        return [Message(role='system', content=sys_prompt)]
        
    def build_discussion_prompt(self, role: Any, discussion_topic: str, existing_positions: List[str], phase: str) -> List[Message]:
        content = f"Topic: {discussion_topic}\nPhase: {phase}\nPositions: {existing_positions}"
        return [Message(role='system', content=f"Role: {getattr(role, 'name', 'Unknown')}"), Message(role='user', content=content)]
        
    def build_task_prompt(self, role: Any, task: str, context: str) -> List[Message]:
        content = f"Task: {task}\nContext: {context}"
        return [Message(role='system', content=f"Role: {getattr(role, 'name', 'Unknown')}"), Message(role='user', content=content)]
        
    def build_capability_analysis_prompt(self, objective: str) -> List[Message]:
        return [Message(role='system', content='You are a capability analyzer.'), Message(role='user', content=f"Objective: {objective}")]
        
    def truncate_to_token_limit(self, messages: List[Message], max_tokens: int) -> List[Message]:
        current_tokens = 0
        truncated = []
        for msg in reversed(messages):
            msg_tokens = len(msg.content) // 4
            if current_tokens + msg_tokens <= max_tokens:
                truncated.insert(0, msg)
                current_tokens += msg_tokens
            else:
                break
        return truncated
