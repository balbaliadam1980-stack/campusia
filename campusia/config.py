"""Configuration centralisée, lue depuis les variables d'environnement."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _env(name: str, default: str) -> str:
    return os.environ.get(name, default)


@dataclass
class Settings:
    # Fournisseur principal : "anthropic", "openai" ou "mock" (tests hors ligne)
    provider: str = field(default_factory=lambda: _env("CAMPUSIA_PROVIDER", "mock"))
    # Fournisseur de secours utilisé si le principal échoue
    fallback_provider: str = field(default_factory=lambda: _env("CAMPUSIA_FALLBACK", "mock"))

    # Modèles par tâche (identifiants d'API, décembre 2026)
    anthropic_chat_model: str = field(default_factory=lambda: _env("ANTHROPIC_CHAT_MODEL", "claude-sonnet-5-5"))
    anthropic_fast_model: str = field(default_factory=lambda: _env("ANTHROPIC_FAST_MODEL", "claude-haiku-5-5"))
    anthropic_expert_model: str = field(default_factory=lambda: _env("ANTHROPIC_EXPERT_MODEL", "claude-opus-5-5"))
    openai_chat_model: str = field(default_factory=lambda: _env("OPENAI_CHAT_MODEL", "gpt-6.2-sol"))
    openai_fast_model: str = field(default_factory=lambda: _env("OPENAI_FAST_MODEL", "gpt-6-luna"))
    openai_expert_model: str = field(default_factory=lambda: _env("OPENAI_EXPERT_MODEL", "gpt-6.2-astra"))

    # Modèle à poids ouverts servi localement (interface compatible OpenAI)
    local_base_url: str = field(default_factory=lambda: _env("LOCAL_BASE_URL", "http://localhost:8000/v1"))
    local_chat_model: str = field(default_factory=lambda: _env("LOCAL_CHAT_MODEL", "modele-local"))
    local_fast_model: str = field(default_factory=lambda: _env("LOCAL_FAST_MODEL", "modele-local"))
    local_expert_model: str = field(default_factory=lambda: _env("LOCAL_EXPERT_MODEL", "modele-local"))

    max_tokens: int = field(default_factory=lambda: int(_env("CAMPUSIA_MAX_TOKENS", "2048")))
    max_agent_steps: int = field(default_factory=lambda: int(_env("CAMPUSIA_MAX_STEPS", "6")))

    corpus_dir: Path = field(default_factory=lambda: Path(_env("CAMPUSIA_CORPUS", str(BASE_DIR / "data" / "cours"))))
    chunk_size: int = 700      # caractères par fragment
    chunk_overlap: int = 120   # recouvrement entre fragments
    top_k: int = 4

    # Budget mensuel (USD) au-delà duquel on bascule sur les modèles rapides
    monthly_budget_usd: float = field(default_factory=lambda: float(_env("CAMPUSIA_BUDGET", "50")))


settings = Settings()
