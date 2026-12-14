# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 13, section 13.5 — page 141
# Extrait du fichier campusia/tools.py de l’application CampusIA (racine du dépôt)

def search_course(self, query: str, k: int = 4) -> str:
    passages = self.kb.search(query, k)
    self.last_sources.extend(p.chunk.id for p in passages)
    if not passages:
        return "Aucun passage trouvé dans les supports de cours."
    return wrap_untrusted([p.render() for p in passages])
