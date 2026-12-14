# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.10 — page 187
# Extrait du fichier campusia/gouvernance.py de l’application CampusIA (racine du dépôt)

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
