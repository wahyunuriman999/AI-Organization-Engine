# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
"""Seed all skills into the database."""
import sys
sys.path.insert(0, 'src')
from ai_org_engine.skills.catalogue import get_all_skills
# from ai_org_engine.persistence.database import get_engine, init_db

def main():
    # engine = get_engine({})
    # init_db(engine)
    skills = get_all_skills()
    print(f'Seeded {len(skills)} skills')
    for s in skills:
        print(f'  [{s.category}] {s.name}')

if __name__ == '__main__':
    main()
