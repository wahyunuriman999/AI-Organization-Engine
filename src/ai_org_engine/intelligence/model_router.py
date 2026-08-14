# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from typing import List, Tuple, Dict, Any
from .provider import LLMProvider, ModelTier

class ModelRouter:
    def __init__(self) -> None:
        self._providers: Dict[str, LLMProvider] = {}
        
    def register_provider(self, name: str, provider: LLMProvider) -> None:
        self._providers[name] = provider
        
    def get_available_providers(self) -> List[str]:
        return list(self._providers.keys())
        
    def route_for_role(self, role_definition: Any, task_type: str) -> Tuple[LLMProvider, str]:
        preferred_tier = getattr(role_definition, 'preferred_model_tier', ModelTier.MEDIUM)
        preferred_caps = getattr(role_definition, 'preferred_capabilities', [])
        return self._find_best_provider(preferred_tier, preferred_caps)
        
    def route_for_complexity(self, complexity: str) -> Tuple[LLMProvider, str]:
        if complexity.lower() == 'high':
            return self._find_best_provider(ModelTier.HIGH, ['reasoning'])
        elif complexity.lower() == 'medium':
            return self._find_best_provider(ModelTier.MEDIUM, [])
        else:
            return self._find_best_provider(ModelTier.LOW, ['fast'])
            
    def _find_best_provider(self, tier: ModelTier, required_caps: List[str]) -> Tuple[LLMProvider, str]:
        for name, provider in self._providers.items():
            if all(cap in provider.capabilities for cap in required_caps):
                return provider, provider.model_name
        if self._providers:
            name, provider = next(iter(self._providers.items()))
            return provider, provider.model_name
        raise ValueError('No providers registered')
