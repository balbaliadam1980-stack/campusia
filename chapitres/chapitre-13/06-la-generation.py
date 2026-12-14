# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 13, section 13.5 — page 140

rep = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=1024,
    messages=[{"role": "user", "content": [
        {"type": "document",
         "source": {"type": "text", "media_type": "text/plain",
                    "data": texte_du_cours},
         "title": "Cours de réseaux", "citations": {"enabled": True}},
        {"type": "text", "text": "Quelle est la différence entre TCP et UDP ?"},
    ]}],
)
for bloc in rep.content:
    if bloc.type == "text":
        print(bloc.text, [c.cited_text for c in (bloc.citations or [])])
