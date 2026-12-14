"""Boucle d'agent indépendante du fournisseur : raisonner, appeler des outils, répondre."""
from __future__ import annotations

import logging
from dataclasses import dataclass, field

from .config import settings
from .costs import cost_usd
from .guardrails import mask_pii
from .llm import ChatRequest, LLMRouter, Message, Usage
from .prompts import TUTEUR
from .tools import ToolRegistry

log = logging.getLogger("campusia.agent")


@dataclass
class AgentResult:
    answer: str
    sources: list[str]
    usage: Usage
    cost_usd: float
    steps: int
    models: list[str] = field(default_factory=list)


class TutorAgent:
    def __init__(self, router: LLMRouter, tools: ToolRegistry, system: str = TUTEUR):
        self.router, self.tools, self.system = router, tools, system

    def run(self, question: str, history: list[Message] | None = None,
            tier: str = "chat") -> AgentResult:
        messages = list(history or []) + [Message("user", mask_pii(question))]
        self.tools.last_sources = []
        usage, cost, models = Usage(), 0.0, []

        for step in range(1, settings.max_agent_steps + 1):
            resp = self.router.chat(ChatRequest(
                system=self.system, messages=messages, tools=self.tools.specs,
                tier=tier, max_tokens=settings.max_tokens))
            usage += resp.usage
            cost += cost_usd(resp.model, resp.usage)
            models.append(resp.model)

            if not resp.tool_calls:   # réponse finale
                return AgentResult(resp.text, sorted(set(self.tools.last_sources)),
                                   usage, cost, step, models)

            messages.append(Message("assistant", resp.text, tool_calls=resp.tool_calls))
            for call in resp.tool_calls:
                log.info("Outil %s(%s)", call.name, call.arguments)
                result = self.tools.execute(call.name, call.arguments)
                messages.append(Message("tool", result, tool_call_id=call.id))

        return AgentResult("Désolé, je n'ai pas pu conclure dans le nombre d'étapes autorisé.",
                           sorted(set(self.tools.last_sources)), usage, cost,
                           settings.max_agent_steps, models)
