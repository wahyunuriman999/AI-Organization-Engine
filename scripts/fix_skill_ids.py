# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""Fix skill IDs: add 'skill.' prefix to all skill IDs and prerequisite references."""
import os
import re

CATALOGUE_DIR = os.path.join('src', 'ai_org_engine', 'skills', 'catalogue')

files_fixed = 0
ids_fixed = 0

for filename in sorted(os.listdir(CATALOGUE_DIR)):
    if not filename.endswith('.py') or filename.startswith('__'):
        continue
    
    filepath = os.path.join(CATALOGUE_DIR, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Fix id= fields: id='engineering.python.core' -> id='skill.engineering.python.core'
    # Match id='...' where value doesn't start with 'skill.'
    content = re.sub(
        r"id='(?!skill\.)([a-z][a-z_.]+)'",
        r"id='skill.\1'",
        content
    )
    
    # Fix prerequisite_skills references: 'engineering.python.core' -> 'skill.engineering.python.core'
    # These appear inside lists like prerequisite_skills=['engineering.python.core']
    # Match strings in list context that look like skill IDs but lack prefix
    content = re.sub(
        r"'(?!skill\.)([a-z]+\.[a-z]+\.[a-z_.]+)'",
        r"'skill.\1'",
        content
    )
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Count changes
        import difflib
        diff = list(difflib.unified_diff(original.splitlines(), content.splitlines()))
        changes = len([d for d in diff if d.startswith('+') and not d.startswith('+++')])
        ids_fixed += changes
        files_fixed += 1
        print(f"  Fixed: {filename} ({changes} lines changed)")

print(f"\nTotal: {files_fixed} files, {ids_fixed} lines changed")
