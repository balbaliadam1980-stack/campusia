"""Outils mis à disposition du modèle (appel de fonctions / tool use)."""
from __future__ import annotations

import json
from typing import Any, Callable

from .guardrails import wrap_untrusted
from .llm.base import ToolSpec
from .rag import KnowledgeBase

SEARCH_COURSE = ToolSpec(
    name="search_course",
    description=("Recherche des passages pertinents dans les supports de cours de "
                 "l'établissement. À utiliser avant de répondre à toute question de cours."),
    parameters={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Requête en langage naturel"},
            "k": {"type": "integer", "minimum": 1, "maximum": 8, "default": 4},
        },
        "required": ["query"],
    },
)

LIST_COURSES = ToolSpec(
    name="list_courses",
    description="Liste les supports de cours disponibles.",
    parameters={"type": "object", "properties": {}},
)

COMPUTE_GRADE = ToolSpec(
    name="compute_grade",
    description=("Calcule une moyenne pondérée sur 20. À utiliser dès qu'un étudiant "
                 "demande un calcul de moyenne : ne calcule jamais de tête."),
    parameters={
        "type": "object",
        "properties": {
            "notes": {"type": "array", "items": {"type": "number", "minimum": 0, "maximum": 20}},
            "coefficients": {"type": "array", "items": {"type": "number", "exclusiveMinimum": 0}},
        },
        "required": ["notes", "coefficients"],
    },
)


class ToolRegistry:
    def __init__(self, kb: KnowledgeBase):
        self.kb = kb
        self.last_sources: list[str] = []
        self._impl: dict[str, Callable[..., str]] = {
            "search_course": self.search_course,
            "list_courses": self.list_courses,
            "compute_grade": self.compute_grade,
        }
        self.specs = [SEARCH_COURSE, LIST_COURSES, COMPUTE_GRADE]

    def execute(self, name: str, arguments: dict[str, Any]) -> str:
        fn = self._impl.get(name)
        if fn is None:
            return json.dumps({"erreur": f"outil inconnu : {name}"})
        try:
            return fn(**arguments)
        except (TypeError, ValueError) as exc:
            # On renvoie l'erreur au modèle pour qu'il corrige son appel
            return json.dumps({"erreur": str(exc)}, ensure_ascii=False)

    # --- implémentations -------------------------------------------------
    def search_course(self, query: str, k: int = 4) -> str:
        passages = self.kb.search(query, k)
        self.last_sources.extend(p.chunk.id for p in passages)
        if not passages:
            return "Aucun passage trouvé dans les supports de cours."
        return wrap_untrusted([p.render() for p in passages])

    def list_courses(self) -> str:
        return json.dumps(self.kb.sources(), ensure_ascii=False)

    @staticmethod
    def compute_grade(notes: list[float], coefficients: list[float]) -> str:
        if len(notes) != len(coefficients) or not notes:
            raise ValueError("notes et coefficients doivent avoir la même longueur (> 0)")
        moyenne = sum(n * c for n, c in zip(notes, coefficients)) / sum(coefficients)
        return json.dumps({"moyenne": round(moyenne, 2)})
