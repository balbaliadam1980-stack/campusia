"""Génération de QCM structurés et validés (sortie JSON via un outil imposé)."""
from __future__ import annotations

from pydantic import BaseModel, Field, ValidationError, field_validator

from .gouvernance import Registre
from .guardrails import wrap_untrusted
from .llm import ChatRequest, LLMRouter, Message, ProviderError, ToolSpec
from .prompts import GENERATEUR_QCM
from .rag import KnowledgeBase


class Question(BaseModel):
    enonce: str = Field(min_length=10)
    choix: list[str] = Field(min_length=4, max_length=4)
    bonne_reponse: int = Field(ge=0, le=3)
    explication: str
    source: str

    @field_validator("choix")
    @classmethod
    def choix_distincts(cls, v: list[str]) -> list[str]:
        if len({c.strip().lower() for c in v}) != 4:
            raise ValueError("les 4 choix doivent être distincts")
        return v


class Quiz(BaseModel):
    questions: list[Question] = Field(min_length=1)


SUBMIT_QUIZ = ToolSpec(
    name="submit_quiz",
    description="Enregistre le QCM généré.",
    parameters=Quiz.model_json_schema(),
)


def generate_quiz(router: LLMRouter, kb: KnowledgeBase, topic: str, n: int = 5,
                  max_attempts: int = 2, finalite: str = "auto_evaluation",
                  registre: Registre | None = None) -> Quiz:
    # Contrôle de finalité AVANT tout appel au modèle : un usage certificatif
    # exige une fiche distincte, qualifiée haut risque, avec contrôle humain.
    (registre or Registre()).verifier("CU-02-qcm-entrainement", finalite)
    passages = kb.search(topic, k=6)
    if not passages:
        raise ValueError(f"Aucun support de cours ne traite de « {topic} »")
    context = wrap_untrusted([p.render() for p in passages])
    prompt = f"Rédige {n} questions sur le thème « {topic} ».\n\n{context}"
    messages = [Message("user", prompt)]

    for attempt in range(max_attempts):
        resp = router.chat(ChatRequest(system=GENERATEUR_QCM, messages=messages,
                                       tools=[SUBMIT_QUIZ], force_tool="submit_quiz",
                                       tier="chat"))
        if not resp.tool_calls:
            raise ProviderError("Le modèle n'a pas renvoyé de QCM")
        call = resp.tool_calls[0]
        try:
            return Quiz.model_validate(call.arguments)
        except ValidationError as exc:
            # Boucle d'auto-correction : on renvoie l'erreur au modèle
            messages += [Message("assistant", "", tool_calls=[call]),
                         Message("tool", f"QCM invalide, corrige : {exc}", tool_call_id=call.id)]
    raise ProviderError("QCM invalide après plusieurs tentatives")
