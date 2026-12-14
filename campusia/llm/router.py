"""Routeur multi-fournisseurs : choix du modèle, repli automatique, budget."""
from __future__ import annotations

import logging
import time

from ..config import settings
from ..costs import tracker
from .base import ChatRequest, ChatResponse, LLMProvider, ProviderError

log = logging.getLogger("campusia.router")


def build_provider(name: str) -> LLMProvider:
    if name == "anthropic":
        from .anthropic_provider import AnthropicProvider
        return AnthropicProvider()
    if name == "openai":
        from .openai_provider import OpenAIProvider
        return OpenAIProvider()
    if name == "local":
        from .local_provider import LocalProvider
        return LocalProvider()
    if name == "mock":
        from .mock_provider import MockProvider
        return MockProvider()
    raise ValueError(f"Fournisseur inconnu : {name}")


class LLMRouter:
    """Essaie le fournisseur principal puis le(s) secours.

    - ``retries`` tentatives par fournisseur avec attente exponentielle ;
    - au-delà du budget mensuel, les requêtes « expert » descendent en « chat »
      et les requêtes « chat » en « fast ».
    """

    def __init__(self, providers: list[LLMProvider] | None = None, retries: int = 2,
                 budget_usd: float | None = None):
        if providers is None:
            names = [settings.provider]
            if settings.fallback_provider and settings.fallback_provider != settings.provider:
                names.append(settings.fallback_provider)
            providers = [build_provider(n) for n in names]
        self.providers = providers
        self.retries = retries
        self.budget_usd = settings.monthly_budget_usd if budget_usd is None else budget_usd

    def _apply_budget(self, request: ChatRequest) -> None:
        if tracker.total_usd >= self.budget_usd:
            downgrade = {"expert": "chat", "chat": "fast", "fast": "fast"}
            new_tier = downgrade[request.tier]
            if new_tier != request.tier:
                log.warning("Budget atteint : %s -> %s", request.tier, new_tier)
                request.tier = new_tier

    def chat(self, request: ChatRequest) -> ChatResponse:
        self._apply_budget(request)
        errors: list[str] = []
        for provider in self.providers:
            for attempt in range(self.retries):
                try:
                    resp = provider.chat(request)
                    tracker.add(resp.model, resp.usage)
                    return resp
                except ProviderError as exc:
                    errors.append(f"{provider.name}#{attempt + 1}: {exc}")
                    log.warning("Échec %s (tentative %d) : %s", provider.name, attempt + 1, exc)
                    time.sleep(min(0.2 * 2 ** attempt, 2.0))
        raise ProviderError("Tous les fournisseurs ont échoué : " + " | ".join(errors))
