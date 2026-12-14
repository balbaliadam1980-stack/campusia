# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 13, section 13.3 — page 136
# Extrait du fichier campusia/rag/chunker.py de l’application CampusIA (racine du dépôt)

def chunk_text(text: str, size: int = 700, overlap: int = 120) -> list[str]:
    """Fenêtre glissante sur les phrases, avec recouvrement."""
    sentences = re.split(r"(?<=[.!?:])\s+", text.replace("\n", " "))
    chunks, current = [], ""
    for s in sentences:
        if len(current) + len(s) + 1 > size and current:
            chunks.append(current.strip())
            current = current[-overlap:] + " " + s if overlap else s
        else:
            current = f"{current} {s}" if current else s
    if current.strip():
            chunks.append(current.strip())
    return chunks
