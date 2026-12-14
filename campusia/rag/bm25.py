"""Index lexical BM25 en Python pur (aucune dépendance, aucun appel réseau).

BM25 reste une base solide pour le RAG ; on peut le combiner à des
embeddings (recherche hybride) comme montré au chapitre 13.
"""
from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter

STOPWORDS = set("""
a au aux avec ce ces cet cette dans de des du elle en est et eux il ils je la le les
leur lui ma mais me même mes moi mon ne nos notre nous on ou où par pas pour qu que qui
sa se ses son sur ta te tes toi ton tu un une vos votre vous y d l c j n s t qu est-ce
quoi quel quelle quels quelles comment pourquoi quand sont été être avoir fait faire
""".split())


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def tokenize(text: str) -> list[str]:
    tokens = re.findall(r"[a-z0-9]+", normalize(text))
    # racinisation légère : on retire le « s » final du pluriel
    return [t[:-1] if len(t) > 3 and t.endswith("s") else t
            for t in tokens if t not in STOPWORDS and len(t) > 1]


class BM25Index:
    def __init__(self, documents: list[str], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.docs = [tokenize(d) for d in documents]
        self.tf = [Counter(d) for d in self.docs]
        self.avgdl = sum(len(d) for d in self.docs) / max(len(self.docs), 1)
        df: Counter[str] = Counter()
        for d in self.docs:
            df.update(set(d))
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def score(self, query: str, i: int) -> float:
        tf, dl, s = self.tf[i], len(self.docs[i]), 0.0
        for t in tokenize(query):
            if t not in tf:
                continue
            f = tf[t]
            s += self.idf[t] * f * (self.k1 + 1) / (
                f + self.k1 * (1 - self.b + self.b * dl / self.avgdl))
        return s

    def search(self, query: str, k: int = 4) -> list[tuple[int, float]]:
        scored = [(i, self.score(query, i)) for i in range(len(self.docs))]
        scored = [x for x in scored if x[1] > 0]
        return sorted(scored, key=lambda x: x[1], reverse=True)[:k]
