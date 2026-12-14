# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.8 — page 182
# Extrait du fichier campusia/quiz.py de l’application CampusIA (racine du dépôt)

for attempt in range(max_attempts):
    resp = router.chat(ChatRequest(system=GENERATEUR_QCM, messages=messages,
                                   tools=[SUBMIT_QUIZ], force_tool="submit_quiz",
                                   tier="chat"))
    call = resp.tool_calls[0]
    try:
        return Quiz.model_validate(call.arguments)
    except ValidationError as exc:
        messages += [Message("assistant", "", tool_calls=[call]),
                     Message("tool", f"QCM invalide, corrige : {exc}", tool_call_id=call.id)]
raise ProviderError("QCM invalide après plusieurs tentatives")
