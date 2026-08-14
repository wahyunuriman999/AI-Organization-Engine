</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List, Dict

class SkillTaxonomy:
    """Taxonomy tree for organizing skills."""
    
    def __init__(self, registry):
        self.registry = registry

    def get_category(self, path: str) -> List[Any]:
        """Get all skills exactly in the given category."""
        return [s for s in self.registry.list_all() if s.category == path]

    def get_parent_category(self, path: str) -> str:
        """Get parent category path."""
        parts = path.split('.')
        if len(parts) <= 1:
            return ""
        return ".".join(parts[:-1])

    def get_children(self, path: str) -> List[str]:
        """Get subcategory paths under the given category."""
        children = set()
        for s in self.registry.list_all():
            if s.category.startswith(path + "."):
                child_sub = s.category[len(path)+1:].split('.')[0]
                children.add(f"{path}.{child_sub}")
        return list(children)

    def search_taxonomy(self, query: str) -> List[str]:
        """Search for categories matching the query."""
        q = query.lower()
        matched = set()
        for s in self.registry.list_all():
            if q in s.category.lower():
                matched.add(s)
        return list(matched)\n