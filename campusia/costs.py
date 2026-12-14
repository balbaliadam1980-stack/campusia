"""Suivi des coûts d'inférence.

Tarifs publics en USD par million de tokens (entrée, sortie), relevés en
décembre 2026 sur les pages de tarifs des éditeurs. Ils évoluent souvent :
vérifiez-les avant toute estimation budgétaire.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from threading import Lock
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # évite l'import circulaire avec campusia.llm
    from .llm.base import Usage

PRICES: dict[str, tuple[float, float]] = {
    # Anthropic
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),     # tarif < 100 000 tokens de prompt
    "claude-fable-5-2": (8.00, 40.00),
    # OpenAI
    "gpt-6.2-astra": (8.00, 40.00),
    "gpt-6.2-sol": (2.00, 10.00),
    "gpt-6.1-sol": (2.00, 10.00),         # génération précédente, encore servie
    "gpt-6.1-terra": (1.00, 5.00),
    "gpt-6-luna": (0.10, 0.50),
    # Tests
    "mock-1": (0.0, 0.0),
}


def cost_usd(model: str, usage: "Usage") -> float:
    pin, pout = PRICES.get(model, (0.0, 0.0))
    return (usage.input_tokens * pin + usage.output_tokens * pout) / 1_000_000


@dataclass
class CostTracker:
    """Cumule les dépenses ; thread-safe pour un serveur web."""
    total_usd: float = 0.0
    by_model: dict[str, float] = field(default_factory=dict)
    _lock: Lock = field(default_factory=Lock, repr=False)

    def add(self, model: str, usage: "Usage") -> float:
        c = cost_usd(model, usage)
        with self._lock:
            self.total_usd += c
            self.by_model[model] = self.by_model.get(model, 0.0) + c
        return c


tracker = CostTracker()
