"""Représentation neutre des échanges avec un LLM.

Chaque fournisseur (Anthropic, OpenAI, simulé) traduit ces objets vers son API
propre. Le reste de l'application ne dépend que de ce module.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal, Protocol

Role = Literal["user", "assistant", "tool"]
Tier = Literal["fast", "chat", "expert"]


@dataclass
class ToolSpec:
    """Description d'un outil exposé au modèle (schéma JSON des paramètres)."""
    name: str
    description: str
    parameters: dict[str, Any]


@dataclass
class ToolCall:
    id: str
    name: str
    arguments: dict[str, Any]


@dataclass
class Message:
    role: Role
    content: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    tool_call_id: str | None = None   # renseigné pour role == "tool"


@dataclass
class Usage:
    input_tokens: int = 0
    output_tokens: int = 0

    def __add__(self, other: "Usage") -> "Usage":
        return Usage(self.input_tokens + other.input_tokens,
                     self.output_tokens + other.output_tokens)


@dataclass
class ChatRequest:
    system: str
    messages: list[Message]
    tools: list[ToolSpec] = field(default_factory=list)
    tier: Tier = "chat"
    max_tokens: int = 2048
    force_tool: str | None = None     # oblige le modèle à appeler cet outil


@dataclass
class ChatResponse:
    text: str
    tool_calls: list[ToolCall]
    usage: Usage
    model: str
    provider: str
    stop_reason: str = "end"


class LLMProvider(Protocol):
    name: str

    def chat(self, request: ChatRequest) -> ChatResponse:  # pragma: no cover - interface
        ...


class ProviderError(RuntimeError):
    """Erreur normalisée (quota, réseau, réponse invalide...)."""
