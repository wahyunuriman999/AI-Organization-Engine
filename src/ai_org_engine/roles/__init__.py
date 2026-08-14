</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from .base_role import RoleDefinition, RoleLevel, RoleLifecycleStatus
from .role_registry import RoleRegistry
from .role_composer import RoleComposer
from .role_validator import RoleValidator

__all__ = ["RoleDefinition", "RoleLevel", "RoleLifecycleStatus", "RoleRegistry", "RoleComposer", "RoleValidator"]\n