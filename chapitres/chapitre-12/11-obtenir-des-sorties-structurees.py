# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.6 — page 126

from pydantic import BaseModel

class Fiche(BaseModel):
    notion: str
    definition: str
    exemple: str
    erreurs_frequentes: list[str]
rep = client.responses.parse(
    model="gpt-6.2-sol",
    input="Fiche de révision sur les jointures SQL.",
    text_format=Fiche,
)
fiche: Fiche = rep.output_parsed
