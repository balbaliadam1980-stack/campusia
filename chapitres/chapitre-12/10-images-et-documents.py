# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.5 — page 125

import base64
from pathlib import Path

pdf = base64.standard_b64encode(Path("reglement.pdf").read_bytes()).decode()

rep = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=1024,
    messages=[{
        "role": "user",
        "content": [
            {"type": "document",
             "source": {"type": "base64", "media_type": "application/pdf",
                        "data": pdf}},
            {"type": "text",
             "text": "Combien d'absences injustifiées sont tolérées ? "
                     "Cite l'article."},
        ],
    }],
)
