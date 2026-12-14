# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 13, section 13.4 — page 138

import numpy as np
from openai import OpenAI

client = OpenAI()

def embed(textes: list[str]) -> np.ndarray:
    rep = client.embeddings.create(model="text-embedding-3-small",
                                   input=textes)
    vecs = np.array([d.embedding for d in rep.data])
    return vecs / np.linalg.norm(vecs, axis=1, keepdims=True)

corpus_vecs = embed([c.text for c in chunks])      # une fois, à l'indexation

def recherche_semantique(question: str, k: int = 4):
    q = embed([question])[0]
    scores = corpus_vecs @ q                         # similarité cosinus
    meilleurs = np.argsort(-scores)[:k]
    return [(chunks[i], float(scores[i])) for i in meilleurs]
