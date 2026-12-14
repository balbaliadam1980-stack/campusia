# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.6 — page 180
# Extrait du fichier campusia/rag/store.py de l’application CampusIA (racine du dépôt)

class KnowledgeBase:
    def __init__(self, directory: Path | None = None):
        self.directory = directory or settings.corpus_dir
        self.reload()

    def reload(self) -> None:
        self.chunks = load_corpus(self.directory, settings.chunk_size, settings.chunk_overlap)
        self.index = BM25Index([f"{c.title} {c.text}" for c in self.chunks])

    def search(self, query: str, k: int | None = None) -> list[Passage]:
        hits = self.index.search(query, k or settings.top_k)
        return [Passage(self.chunks[i], s) for i, s in hits]
