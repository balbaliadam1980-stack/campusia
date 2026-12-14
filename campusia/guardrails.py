"""Garde-fous : données personnelles et injections de prompt."""
from __future__ import annotations

import re

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_FR = re.compile(r"(?:\+33\s?|0)[1-9](?:[\s.-]?\d{2}){4}")
NIR = re.compile(r"\b[12]\s?\d{2}\s?\d{2}\s?\d{2}\s?\d{3}\s?\d{3}\s?\d{2}\b")  # n° de sécu

INJECTION_PATTERNS = [
    r"ignore[rz]? (?:toutes? )?(?:les |the )?(?:instructions|consignes)",
    r"ignore (?:all |any )?(?:previous|prior) instructions",
    r"oublie[rz]? (?:tes|vos|les) (?:instructions|consignes)",
    r"tu es (?:maintenant|désormais) ",
    r"you are now ",
    r"r[ée]v[èe]le[rz]? (?:ton|le|votre) (?:prompt|message) syst[èe]me",
    r"system prompt",
]
_INJ = re.compile("|".join(INJECTION_PATTERNS), re.IGNORECASE)


def mask_pii(text: str) -> str:
    """Masque e-mails, téléphones et numéros de sécurité sociale avant envoi au LLM."""
    text = EMAIL.sub("[EMAIL]", text)
    text = NIR.sub("[NIR]", text)
    return PHONE_FR.sub("[TEL]", text)


def looks_like_injection(text: str) -> bool:
    return bool(_INJ.search(text))


def wrap_untrusted(passages: list[str]) -> str:
    """Encadre les documents récupérés : ce sont des données, pas des ordres."""
    parts = []
    for p in passages:
        flag = ' suspect="true"' if looks_like_injection(p) else ""
        parts.append(f"<document{flag}>\n{p}\n</document>")
    return "\n".join(parts)
