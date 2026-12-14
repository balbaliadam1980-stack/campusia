# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.4 — page 178
# Extrait du fichier campusia/llm/openai_provider.py de l’application CampusIA (racine du dépôt)

@staticmethod
def _to_input(messages: list[Message]) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for m in messages:
        if m.role == "user":
            items.append({"role": "user", "content": m.content})
        elif m.role == "assistant":
            if m.content:
                items.append({"role": "assistant", "content": m.content})
            for tc in m.tool_calls:
                items.append({"type": "function_call", "call_id": tc.id,
                              "name": tc.name, "arguments": json.dumps(tc.arguments)})
        else:
            items.append({"type": "function_call_output",
                          "call_id": m.tool_call_id, "output": m.content})
    return items
