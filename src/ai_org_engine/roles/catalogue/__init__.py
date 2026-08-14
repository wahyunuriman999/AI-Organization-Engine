</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List
from ..base_role import RoleDefinition
from .executive import EXECUTIVE_ROLES
from .engineering import ENGINEERING_ROLES
from .product import PRODUCT_ROLES
from .design import DESIGN_ROLES
from .marketing import MARKETING_ROLES
from .finance import FINANCE_ROLES
from .legal import LEGAL_ROLES
from .hr import HR_ROLES
from .operations import OPERATIONS_ROLES
from .security import SECURITY_ROLES

def get_all_roles() -> List[RoleDefinition]:
    all_roles = []
    all_roles.extend(EXECUTIVE_ROLES)
    all_roles.extend(ENGINEERING_ROLES)
    all_roles.extend(PRODUCT_ROLES)
    all_roles.extend(DESIGN_ROLES)
    all_roles.extend(MARKETING_ROLES)
    all_roles.extend(FINANCE_ROLES)
    all_roles.extend(LEGAL_ROLES)
    all_roles.extend(HR_ROLES)
    all_roles.extend(OPERATIONS_ROLES)
    all_roles.extend(SECURITY_ROLES)
    return all_roles\n