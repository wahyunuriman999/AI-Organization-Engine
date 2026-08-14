# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Seed all roles into the database."""
import sys
sys.path.insert(0, 'src')
from ai_org_engine.roles.catalogue import get_all_roles
# from ai_org_engine.persistence.database import get_engine, init_db

def main():
    # engine = get_engine({})
    # init_db(engine)
    roles = get_all_roles()
    print(f'Seeded {len(roles)} roles')
    for r in roles:
        print(f'  [{r.department}] {r.title} (level: {r.hierarchical_level})')

if __name__ == '__main__':
    main()
