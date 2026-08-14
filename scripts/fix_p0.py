"""
P0 Fix: Repository Integrity
Removes contamination lines and ensures AEGIS proprietary header on all .py files.
"""
import os
import sys

AEGIS_HEADER = '''# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
'''

CONTAMINATION_PATTERNS = [
    '</Agent System Instructions>',
    '<=',
    '<Agent System Instructions>',
    '<!',
]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = ['src', 'tests', 'scripts']

stats = {'cleaned': 0, 'header_added': 0, 'already_clean': 0, 'total': 0}


def is_contaminated(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    for pattern in CONTAMINATION_PATTERNS:
        if stripped.startswith(pattern):
            return True
    # Catch angle-bracket XML-like lines that aren't comments
    if stripped.startswith('<') and not stripped.startswith('#'):
        return True
    return False


def has_aegis_header(lines: list[str]) -> bool:
    content = '\n'.join(lines[:10])
    return 'AEGIS COGNITIVE RUNTIME PLATFORM' in content


def fix_file(filepath: str) -> None:
    stats['total'] += 1
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()
    except Exception as e:
        print(f'  ERROR reading {filepath}: {e}')
        return
    
    if not lines:
        return
    
    # Phase 1: Remove contamination lines from the top
    cleaned_lines = []
    past_contamination = False
    removed = 0
    
    for i, line in enumerate(lines):
        if not past_contamination and is_contaminated(line):
            removed += 1
            continue
        elif not past_contamination and line.strip() == '' and removed > 0:
            # Skip blank lines right after contamination
            continue
        else:
            past_contamination = True
            cleaned_lines.append(line)
    
    if removed > 0:
        stats['cleaned'] += 1
        print(f'  CLEANED {removed} contamination lines: {os.path.relpath(filepath, ROOT)}')
    
    # Phase 2: Ensure AEGIS header exists
    if not has_aegis_header(cleaned_lines):
        # Add header at top
        header_lines = [l + '\n' for l in AEGIS_HEADER.strip().split('\n')]
        header_lines.append('\n')
        cleaned_lines = header_lines + cleaned_lines
        stats['header_added'] += 1
        print(f'  HEADER ADDED: {os.path.relpath(filepath, ROOT)}')
    
    if removed > 0 or not has_aegis_header(lines):
        with open(filepath, 'w', encoding='utf-8', newline='\n') as f:
            f.writelines(cleaned_lines)
    else:
        stats['already_clean'] += 1


def main():
    print(f'P0 Fix: Repository Integrity Check')
    print(f'Root: {ROOT}')
    print(f'Scanning directories: {DIRS}')
    print()
    
    for dir_name in DIRS:
        dir_path = os.path.join(ROOT, dir_name)
        if not os.path.exists(dir_path):
            continue
        for root, dirs, files in os.walk(dir_path):
            for fname in sorted(files):
                if fname.endswith('.py'):
                    fix_file(os.path.join(root, fname))
    
    print()
    print(f'=== RESULTS ===')
    print(f'Total .py files scanned: {stats["total"]}')
    print(f'Files cleaned (contamination removed): {stats["cleaned"]}')
    print(f'Files with header added: {stats["header_added"]}')
    print(f'Files already clean: {stats["already_clean"]}')
    
    # Phase 3: Verify
    print()
    print('=== VERIFICATION ===')
    errors = 0
    for dir_name in DIRS:
        dir_path = os.path.join(ROOT, dir_name)
        if not os.path.exists(dir_path):
            continue
        for root, dirs, files in os.walk(dir_path):
            for fname in sorted(files):
                if fname.endswith('.py'):
                    fpath = os.path.join(root, fname)
                    with open(fpath, 'r', encoding='utf-8') as f:
                        first = f.readline().strip()
                    if first.startswith('<'):
                        print(f'  STILL CONTAMINATED: {os.path.relpath(fpath, ROOT)}')
                        errors += 1
    
    if errors == 0:
        print('  All files clean. P0 resolved.')
    else:
        print(f'  {errors} files still contaminated!')
        sys.exit(1)


if __name__ == '__main__':
    main()
