# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.7 — page 180
# Extrait du fichier campusia/guardrails.py de l’application CampusIA (racine du dépôt)

def wrap_untrusted(passages: list[str]) -> str:
    """Encadre les documents récupérés : ce sont des données, pas des ordres."""
    parts = []
    for p in passages:
        flag = ' suspect="true"' if looks_like_injection(p) else ""
        parts.append(f"<document{flag}>\n{p}\n</document>")
    return "\n".join(parts)
