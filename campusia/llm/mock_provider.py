"""Fournisseur simulé, déterministe, pour les tests et les démonstrations hors ligne.

Il imite le comportement d'un modèle « agentique » :
1. à la première question, il appelle l'outil de recherche ;
2. quand il reçoit les résultats, il rédige une réponse citant les sources ;
3. si on lui impose l'outil ``submit_quiz``, il fabrique un QCM à partir du contexte.
"""
from __future__ import annotations

import re

from .base import ChatRequest, ChatResponse, ToolCall, Usage


def _estimate_tokens(text: str) -> int:
    # Approximation usuelle : ~4 caractères par token
    return max(1, len(text) // 4)


class MockProvider:
    name = "mock"

    def __init__(self) -> None:
        self.calls = 0

    def chat(self, request: ChatRequest) -> ChatResponse:
        self.calls += 1
        prompt_text = request.system + " ".join(m.content for m in request.messages)
        usage_in = _estimate_tokens(prompt_text)
        tool_names = {t.name for t in request.tools}
        last = request.messages[-1]

        if request.force_tool == "submit_quiz":
            quiz = self._build_quiz(last.content)
            return self._resp("", [ToolCall("mock-quiz", "submit_quiz", quiz)], usage_in, 200)

        paires = re.findall(r"(\d+(?:[.,]\d+)?)\s*coef\w*\s*(\d+(?:[.,]\d+)?)", last.content)
        if last.role == "user" and "compute_grade" in tool_names and "moyenne" in last.content.lower() and paires:
            notes = [float(n.replace(",", ".")) for n, _ in paires]
            coefs = [float(c.replace(",", ".")) for _, c in paires]
            call = ToolCall(f"mock-{self.calls}", "compute_grade",
                            {"notes": notes, "coefficients": coefs})
            return self._resp("", [call], usage_in, 20)

        if last.role == "user" and "search_course" in tool_names:
            call = ToolCall(f"mock-{self.calls}", "search_course",
                            {"query": last.content, "k": 3})
            return self._resp("", [call], usage_in, 20)

        if last.role == "tool":
            sources = re.findall(r"\[source: ([^\]]+)\]", last.content)
            passages = re.findall(r"\[source: [^\]]+\]\n(.+)", last.content)
            if not passages and "[source" not in last.content and "rreur" not in last.content:
                answer = f"Résultat de l'outil : {last.content}"
            elif not passages:
                answer = "Je ne trouve pas cette information dans les supports de cours."
            else:
                first = passages[0].strip()
                answer = f"D'après le cours : {first} [{sources[0]}]"
            return self._resp(answer, [], usage_in, _estimate_tokens(answer))

        echo = "Réponse simulée : " + last.content[:200]
        return self._resp(echo, [], usage_in, _estimate_tokens(echo))

    def _resp(self, text, calls, tin, tout) -> ChatResponse:
        return ChatResponse(text=text, tool_calls=calls, usage=Usage(tin, tout),
                            model="mock-1", provider=self.name,
                            stop_reason="tool_use" if calls else "end")

    @staticmethod
    def _build_quiz(context: str) -> dict:
        n_match = re.search(r"(\d+) questions", context)
        n = int(n_match.group(1)) if n_match else 3
        corps = "\n".join(re.findall(r"\[source: [^\]]+\]\n(.+)", context)) or context
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", corps)
                     if len(s.strip()) > 40][: max(n, 1)]
        source = (re.findall(r"\[source: ([^\]]+)\]", context) or ["inconnu"])[0]
        questions = []
        for i in range(n):
            base = sentences[i % len(sentences)] if sentences else "Notion du cours."
            questions.append({
                "enonce": f"Laquelle de ces affirmations est exacte ? (Q{i + 1})",
                "choix": [base[:150], "Aucune de ces réponses.",
                          "Cette notion n'existe pas.", "Toutes les réponses."],
                "bonne_reponse": 0,
                "explication": "L'affirmation A reprend le support de cours.",
                "source": source,
            })
        return {"questions": questions}
