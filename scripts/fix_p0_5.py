# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

"""
P0.5 Fix: Remove literal \\n from source files.
The generator script wrote literal backslash-n instead of actual newlines.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = ['src', 'tests', 'scripts']

fixed = 0
total = 0

for dir_name in DIRS:
    dir_path = os.path.join(ROOT, dir_name)
    if not os.path.exists(dir_path):
        continue
    for root, dirs, files in os.walk(dir_path):
        for fname in sorted(files):
            if not fname.endswith('.py'):
                continue
            total += 1
            fpath = os.path.join(root, fname)
            
            with open(fpath, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
            
            original = content
            
            # Fix literal \n at end of lines (outside strings)
            # Pattern: ]\n or "\n at end of line (literal backslash-n)
            content = content.replace('\\n\n', '\n')
            content = content.replace('\\n\r\n', '\r\n')
            
            # Fix remaining trailing \n that are not inside strings
            lines = content.split('\n')
            new_lines = []
            for line in lines:
                # If line ends with literal \n and it's not inside a string
                if line.rstrip().endswith('\\n') and not line.rstrip().endswith("'\\n'") and not line.rstrip().endswith('"\\n"'):
                    line = line.rstrip()
                    if line.endswith('\\n'):
                        line = line[:-2]
                new_lines.append(line)
            content = '\n'.join(new_lines)
            
            if content != original:
                with open(fpath, 'w', encoding='utf-8', newline='\n') as f:
                    f.write(content)
                fixed += 1
                print(f'  FIXED: {os.path.relpath(fpath, ROOT)}')

print(f'\nTotal scanned: {total}')
print(f'Files fixed: {fixed}')
