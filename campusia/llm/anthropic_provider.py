"""Connecteur Claude (API Messages d'Anthropic)."""
from __future__ import annotations

from typing import Any

from ..config import settings
from .base import ChatRequest, ChatResponse, Message, ProviderError, ToolCall, Usage


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, client: Any | None = None):
        if client is None:
            try:
                import anthropic  # import paresseux : SDK facultatif pour les tests
            except ImportError as exc:  # pragma: no cover
                raise ProviderError("Installez le SDK : pip install anthropic") from exc
            client = anthropic.Anthropic()  # lit ANTHROPIC_API_KEY
        self.client = client

    def _model(self, tier: str) -> str:
        return {
            "fast": settings.anthropic_fast_model,
            "chat": settings.anthropic_chat_model,
            "expert": settings.anthropic_expert_model,
        }[tier]

    @staticmethod
    def _to_messages(messages: list[Message]) -> list[dict[str, Any]]:
        """Traduit l'historique neutre en blocs de contenu Anthropic.

        Les résultats d'outils consécutifs sont regroupés dans un seul message
        « user », comme l'exige l'API.
        """
        out: list[dict[str, Any]] = []
        for m in messages:
            if m.role == "user":
                out.append({"role": "user", "content": m.content})
            elif m.role == "assistant":
                blocks: list[dict[str, Any]] = []
                if m.content:
                    blocks.append({"type": "text", "text": m.content})
                for tc in m.tool_calls:
                    blocks.append({"type": "tool_use", "id": tc.id,
                                   "name": tc.name, "input": tc.arguments})
                out.append({"role": "assistant", "content": blocks})
            else:  # résultat d'outil
                block = {"type": "tool_result", "tool_use_id": m.tool_call_id,
                         "content": m.content}
                if out and out[-1]["role"] == "user" and isinstance(out[-1]["content"], list):
                    out[-1]["content"].append(block)
                else:
                    out.append({"role": "user", "content": [block]})
        return out

    def chat(self, request: ChatRequest) -> ChatResponse:
        model = self._model(request.tier)
        kwargs: dict[str, Any] = {
            "model": model,
            "max_tokens": request.max_tokens,
            "system": request.system,
            "messages": self._to_messages(request.messages),
        }
        if request.tools:
            kwargs["tools"] = [
                {"name": t.name, "description": t.description, "input_schema": t.parameters}
                for t in request.tools
            ]
        if request.force_tool:
            kwargs["tool_choice"] = {"type": "tool", "name": request.force_tool}
        try:
            resp = self.client.messages.create(**kwargs)
        except Exception as exc:  # erreurs réseau, 429, 529...
            raise ProviderError(f"Anthropic : {exc}") from exc

        text_parts: list[str] = []
        calls: list[ToolCall] = []
        for block in resp.content:
            if block.type == "text":
                text_parts.append(block.text)
            elif block.type == "tool_use":
                calls.append(ToolCall(id=block.id, name=block.name, arguments=dict(block.input)))
        return ChatResponse(
            text="".join(text_parts),
            tool_calls=calls,
            usage=Usage(resp.usage.input_tokens, resp.usage.output_tokens),
            model=model,
            provider=self.name,
            stop_reason=resp.stop_reason or "end",
        )
