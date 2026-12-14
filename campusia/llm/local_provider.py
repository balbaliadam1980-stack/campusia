"""Connecteur pour un modèle à poids ouverts servi localement.

Cible tout serveur exposant l'interface « Chat Completions » compatible OpenAI
(par exemple un serveur d'inférence installé dans l'établissement). Les données
ne quittent pas l'infrastructure de l'établissement.
"""
from __future__ import annotations

import json
from typing import Any

from ..config import settings
from .base import ChatRequest, ChatResponse, Message, ProviderError, ToolCall, Usage


class LocalProvider:
    name = "local"

    def __init__(self, client: Any | None = None):
        if client is None:
            try:
                from openai import OpenAI
            except ImportError as exc:  # pragma: no cover
                raise ProviderError("Installez le SDK : pip install openai") from exc
            client = OpenAI(base_url=settings.local_base_url, api_key="non-utilisee")
        self.client = client

    def _model(self, tier: str) -> str:
        return {"fast": settings.local_fast_model, "chat": settings.local_chat_model,
                "expert": settings.local_expert_model}[tier]

    @staticmethod
    def _to_messages(system: str, messages: list[Message]) -> list[dict[str, Any]]:
        """Historique neutre -> messages Chat Completions (rôle « tool » natif)."""
        out: list[dict[str, Any]] = [{"role": "system", "content": system}]
        for m in messages:
            if m.role == "tool":
                out.append({"role": "tool", "tool_call_id": m.tool_call_id, "content": m.content})
            elif m.role == "assistant" and m.tool_calls:
                out.append({"role": "assistant", "content": m.content or None,
                            "tool_calls": [{"id": tc.id, "type": "function",
                                            "function": {"name": tc.name,
                                                         "arguments": json.dumps(tc.arguments)}}
                                           for tc in m.tool_calls]})
            else:
                out.append({"role": m.role, "content": m.content})
        return out

    def chat(self, request: ChatRequest) -> ChatResponse:
        model = self._model(request.tier)
        kwargs: dict[str, Any] = {"model": model, "max_tokens": request.max_tokens,
                                  "messages": self._to_messages(request.system, request.messages)}
        if request.tools:
            kwargs["tools"] = [{"type": "function", "function": {
                "name": t.name, "description": t.description, "parameters": t.parameters}}
                for t in request.tools]
        if request.force_tool:
            kwargs["tool_choice"] = {"type": "function", "function": {"name": request.force_tool}}
        try:
            resp = self.client.chat.completions.create(**kwargs)
        except Exception as exc:
            raise ProviderError(f"Serveur local : {exc}") from exc

        msg = resp.choices[0].message
        calls = []
        for tc in msg.tool_calls or []:
            try:
                calls.append(ToolCall(tc.id, tc.function.name, json.loads(tc.function.arguments or "{}")))
            except json.JSONDecodeError as exc:
                raise ProviderError("Arguments d'outil non JSON") from exc
        return ChatResponse(text=msg.content or "", tool_calls=calls,
                            usage=Usage(resp.usage.prompt_tokens, resp.usage.completion_tokens),
                            model=model, provider=self.name,
                            stop_reason="tool_use" if calls else "end")
