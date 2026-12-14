"""Gouvernance par cas d'usage : registre, qualification AI Act et contrôle de finalité.

Le registre (gouvernance/registre.json) décrit chaque cas d'usage : système,
finalité, utilisateurs, données, qualification, base légale, responsable et
date de réexamen. Le code refuse toute utilisation dont la finalité n'est pas
couverte par une fiche valide : la gouvernance n'est pas qu'un document.
"""
from __future__ import annotations

import hashlib
import hmac
import json
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from enum import Enum
from pathlib import Path

from .config import BASE_DIR

REGISTRE = BASE_DIR / "gouvernance" / "registre.json"


class Qualification(str, Enum):
    INTERDIT = "interdit"
    HAUT_RISQUE = "haut_risque"
    TRANSPARENCE = "transparence"
    MINIMAL = "minimal"


# Finalités de l'annexe III (point 3, éducation) qui font basculer en haut risque
FINALITES_HAUT_RISQUE = {"admission", "evaluation_certificative", "orientation", "surveillance_examen"}
PRATIQUES_INTERDITES = {"reconnaissance_emotions", "notation_sociale"}


def qualifier(finalite: str, interagit_avec_personnes: bool) -> Qualification:
    """Qualification probable d'un usage selon le règlement (UE) 2024/1689 modifié."""
    if finalite in PRATIQUES_INTERDITES:
        return Qualification.INTERDIT
    if finalite in FINALITES_HAUT_RISQUE:
        return Qualification.HAUT_RISQUE
    if interagit_avec_personnes:
        return Qualification.TRANSPARENCE  # article 50 : informer qu'il s'agit d'une IA
    return Qualification.MINIMAL


@dataclass
class CasUsage:
    id: str
    systeme: str
    finalite: str
    utilisateurs: list[str]
    donnees: list[str]
    interagit_avec_personnes: bool
    qualification: Qualification
    base_legale: str
    responsable: str
    reexamen: date
    controle_humain: bool = False
    fournisseurs: list[str] = field(default_factory=list)

    @classmethod
    def depuis_dict(cls, d: dict) -> "CasUsage":
        d = dict(d)
        d["qualification"] = Qualification(d["qualification"])
        d["reexamen"] = date.fromisoformat(d["reexamen"])
        return cls(**d)

    def anomalies(self, aujourd_hui: date | None = None) -> list[str]:
        """Écarts entre la fiche et les règles du cadre de gouvernance."""
        aujourd_hui = aujourd_hui or date.today()
        attendue = qualifier(self.finalite, self.interagit_avec_personnes)
        pb = []
        if self.qualification != attendue:
            pb.append(f"qualification déclarée {self.qualification.value}, attendue {attendue.value}")
        if attendue is Qualification.INTERDIT:
            pb.append("pratique interdite : le cas d'usage ne peut pas être autorisé")
        if attendue is Qualification.HAUT_RISQUE and not self.controle_humain:
            pb.append("haut risque sans contrôle humain désigné")
        if self.reexamen < aujourd_hui:
            pb.append(f"date de réexamen dépassée ({self.reexamen.isoformat()})")
        return pb


class UsageNonAutorise(PermissionError):
    """Levée quand une fonction est appelée pour une finalité non couverte par le registre."""


class Registre:
    def __init__(self, chemin: Path = REGISTRE):
        brut = json.loads(Path(chemin).read_text(encoding="utf-8"))
        self.cas = {c["id"]: CasUsage.depuis_dict(c) for c in brut["cas_usage"]}

    def verifier(self, cas_id: str, finalite: str, aujourd_hui: date | None = None) -> CasUsage:
        """Contrôle de finalité : appelé avant chaque usage d'une fonction d'IA."""
        cas = self.cas.get(cas_id)
        if cas is None:
            raise UsageNonAutorise(f"cas d'usage inconnu : {cas_id}")
        if finalite != cas.finalite:
            raise UsageNonAutorise(
                f"finalité « {finalite} » non couverte par la fiche {cas_id} "
                f"(finalité autorisée : « {cas.finalite} ») : ouvrir une nouvelle fiche")
        if pb := cas.anomalies(aujourd_hui):
            raise UsageNonAutorise(f"fiche {cas_id} non conforme : " + " ; ".join(pb))
        return cas


# --- Journalisation pseudonymisée -------------------------------------------

def pseudonymiser(identifiant: str, secret: bytes) -> str:
    """Pseudonyme stable (HMAC-SHA256) : non réversible sans le secret détenu par le DPO."""
    return hmac.new(secret, identifiant.encode("utf-8"), hashlib.sha256).hexdigest()[:16]


@dataclass
class EntreeJournal:
    horodatage: datetime
    pseudonyme: str
    cas_usage: str
    modele: str
    sources: list[str]
    refus: bool


class Journal:
    """Journal d'usage à durée de conservation limitée (minimisation, RGPD art. 5)."""

    def __init__(self, secret: bytes, conservation_jours: int = 90):
        self.secret, self.conservation = secret, timedelta(days=conservation_jours)
        self.entrees: list[EntreeJournal] = []

    def consigner(self, etudiant: str, cas_usage: str, modele: str, sources: list[str],
                  refus: bool = False, quand: datetime | None = None) -> EntreeJournal:
        e = EntreeJournal(quand or datetime.now(timezone.utc), pseudonymiser(etudiant, self.secret),
                          cas_usage, modele, sources, refus)
        self.entrees.append(e)  # ni la question ni la réponse ne sont conservées
        return e

    def purger(self, maintenant: datetime | None = None) -> int:
        limite = (maintenant or datetime.now(timezone.utc)) - self.conservation
        avant = len(self.entrees)
        self.entrees = [e for e in self.entrees if e.horodatage >= limite]
        return avant - len(self.entrees)


MENTION_ARTICLE_50 = ("Vous échangez avec CampusIA, un assistant fondé sur l'intelligence "
                      "artificielle. Ses réponses peuvent contenir des erreurs : vérifiez-les "
                      "dans les supports cités.")
