# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 17, section 17.5 — page 198

def classer_et_orienter(ticket_id: str, texte: str):
    reponse = router.chat(ChatRequest(system=PROMPT_TRI, tier="fast",
                                      messages=[Message("user", texte)]))
    try:
        resultat = json.loads(reponse.text)
        categorie = resultat["categorie"]
        confiance = float(resultat["confiance"])
    except (json.JSONDecodeError, KeyError, ValueError):
        return transmettre_a_un_humain(ticket_id, "sortie illisible")   # repli
    if categorie not in CATEGORIES or confiance < 0.6:
        return transmettre_a_un_humain(ticket_id, "confiance insuffisante")
    return orienter(ticket_id, categorie)

def envoyer_une_seule_fois(ticket_id: str, corps: str):
    if registre.existe(ticket_id):          # déjà traité : aucune action
        return registre.lire(ticket_id)
    resultat = messagerie.envoyer(ticket_id, corps)
    registre.enregistrer(ticket_id, resultat)
    return resultat
