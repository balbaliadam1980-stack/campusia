"""Connecteur OpenAI (API Responses)."""
from __future__ import annotations

import json
from typing import Any

from ..config import settings
from .base import ChatRequest, ChatResponse, Message, ProviderError, ToolCall, Usage


class OpenAIProvider:
    name = "openai"

    def __init__(self, client: Any | None = None):
        if client is None:
            try:
                from openai import OpenAI
            except ImportError as exc:  # pragma: no cover
                raise ProviderError("Installez le SDK : pip install openai") from exc
            client = OpenAI()  # lit OPENAI_API_KEY
        self.client = client

    def _model(self, tier: str) -> str:
        return {
            "fast": settings.openai_fast_model,
            "chat": settings.openai_chat_model,
            "expert": settings.openai_expert_model,
        }[tier]

    @staticmethod
    def _to_input(messages: list[Message]) -> list[dict[str, Any]]:
        """Traduit l'historique neutre en « items » de l'API Responses."""
        items: list[dict[str, Any]] = []
        for m in messages:
            if m.role == "user":
                items.append({"role": "user", "content": m.content})
            elif m.role == "assistant":
                if m.content:
                    items.append({"role": "assistant", "content": m.content})
                for tc in m.tool_calls:
                    items.append({"type": "function_call", "call_id": tc.id,
                                  "name": tc.name, "arguments": json.dumps(tc.arguments)})
            else:
                items.append({"type": "function_call_output",
                              "call_id": m.tool_call_id, "output": m.content})
        return items

    def chat(self, request: ChatRequest) -> ChatResponse:
        model = self._model(request.tier)
        kwargs: dict[str, Any] = {
            "model": model,
            "instructions": request.system,
            "input": self._to_input(request.messages),
            "max_output_tokens": request.max_tokens,
        }
        if request.tools:
            kwargs["tools"] = [
                {"type": "function", "name": t.name, "description": t.description,
                 "parameters": t.parameters}
                for t in request.tools
            ]
        if request.force_tool:
            kwargs["tool_choice"] = {"type": "function", "name": request.force_tool}
        try:
            resp = self.client.responses.create(**kwargs)
        except Exception as exc:
            raise ProviderError(f"OpenAI : {exc}") from exc

        calls: list[ToolCall] = []
        for item in resp.output:
            if getattr(item, "type", "") == "function_call":
                try:
                    args = json.loads(item.arguments or "{}")
                except json.JSONDecodeError as exc:
                    raise ProviderError("Arguments d'outil non JSON") from exc
                calls.append(ToolCall(id=item.call_id, name=item.name, arguments=args))
        return ChatResponse(
            text=resp.output_text or "",
            tool_calls=calls,
            usage=Usage(resp.usage.input_tokens, resp.usage.output_tokens),
            model=model,
            provider=self.name,
            stop_reason="tool_use" if calls else "end",
        )
