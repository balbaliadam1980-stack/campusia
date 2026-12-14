# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.10 — page 185
# Extrait du fichier campusia/api.py de l’application CampusIA (racine du dépôt)

@app.post("/api/ask", response_model=AskOut)
def ask(body: AskIn) -> AskOut:
    if looks_like_injection(body.question):
        raise HTTPException(400, "Requête refusée : tentative de contournement détectée.")
    sid = body.session_id or str(uuid.uuid4())
    history = list(sessions[sid])
    try:
        res = agent.run(body.question, history, tier="expert" if body.expert else "chat")
    except ProviderError as exc:
        raise HTTPException(503, f"Service IA indisponible : {exc}") from exc
    sessions[sid].extend([Message("user", body.question), Message("assistant", res.answer)])
    return AskOut(session_id=sid, answer=res.answer, sources=res.sources, ...)

@app.post("/api/quiz", response_model=Quiz)
def quiz(body: QuizIn) -> Quiz:
    try:
        return generate_quiz(router, kb, body.topic, body.n, finalite=body.finalite)
    except UsageNonAutorise as exc:   # finalité non couverte par le registre
        raise HTTPException(403, str(exc)) from exc
    except ValueError as exc:         # aucun support ne traite du thème
        raise HTTPException(404, str(exc)) from exc
    except ProviderError as exc:
        raise HTTPException(503, str(exc)) from exc
