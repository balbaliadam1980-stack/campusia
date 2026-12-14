# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.6 — page 127

outil = {
    "name": "enregistrer_fiche",
    "description": "Enregistre la fiche de révision.",
    "input_schema": Fiche.model_json_schema(),
}
rep = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=1024,
    tools=[outil],
    tool_choice={"type": "tool", "name": "enregistrer_fiche"},
    messages=[{"role": "user",
               "content": "Fiche de révision sur les jointures SQL."}],
)
bloc = next(b for b in rep.content if b.type == "tool_use")
fiche = Fiche.model_validate(bloc.input)
