# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 13, section 13.4 — page 139

def fusion_rrf(classements: list[list[str]], k: int = 60) -> list[str]:
    """Fusionne plusieurs listes d'identifiants classées par pertinence."""
    scores: dict[str, float] = {}
    for classement in classements:
        for rang, doc_id in enumerate(classement, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rang)
    return sorted(scores, key=scores.get, reverse=True)

lexical = [c.chunk.id for c in kb.search(question, k=20)]
semantique = [c.id for c, _ in recherche_semantique(question, k=20)]
top = fusion_rrf([lexical, semantique])[:4]
