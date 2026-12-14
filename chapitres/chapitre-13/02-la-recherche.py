# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 13, section 13.4 — page 138
# Extrait du fichier campusia/rag/bm25.py de l’application CampusIA (racine du dépôt)

def score(self, query: str, i: int) -> float:
    tf, dl, s = self.tf[i], len(self.docs[i]), 0.0
    for t in tokenize(query):
        if t not in tf:
            continue
        f = tf[t]
        s += self.idf[t] * f * (self.k1 + 1) / (
            f + self.k1 * (1 - self.b + self.b * dl / self.avgdl))
    return s
