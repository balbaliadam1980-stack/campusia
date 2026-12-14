# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 17, section 17.1 — page 191

JUGE = """Tu évalues la réponse d'un assistant pédagogique.
Note de 1 à 5 chacun des critères : exactitude (par rapport aux extraits),
citation des sources, clarté. Réponds en JSON :
{"exactitude": n, "citations": n, "clarte": n, "commentaire": "..."}"""

def juger(router, question, extraits, reponse) -> dict:
    prompt = (f"<question>{question}</question>\n<extraits>{extraits}</extraits>\n"
              f"<reponse>{reponse}</reponse>")
    rep = router.chat(ChatRequest(system=JUGE, tier="expert",
                                  messages=[Message("user", prompt)]))
    return json.loads(rep.text)
