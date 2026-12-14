# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 14, section 14.2 — page 149
# Extrait du fichier campusia/agent.py de l’application CampusIA (racine du dépôt)

for step in range(1, settings.max_agent_steps + 1):
    resp = self.router.chat(ChatRequest(
        system=self.system, messages=messages, tools=self.tools.specs,
        tier=tier, max_tokens=settings.max_tokens))
    usage += resp.usage
    cost += cost_usd(resp.model, resp.usage)

    if not resp.tool_calls:                       # réponse finale
        return AgentResult(resp.text, sorted(set(self.tools.last_sources)),
                           usage, cost, step, models)

    messages.append(Message("assistant", resp.text, tool_calls=resp.tool_calls))
    for call in resp.tool_calls:
        result = self.tools.execute(call.name, call.arguments)
        messages.append(Message("tool", result, tool_call_id=call.id))
