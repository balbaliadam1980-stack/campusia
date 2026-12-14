# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.4 — page 177
# Extrait du fichier campusia/llm/anthropic_provider.py de l’application CampusIA (racine du dépôt)

@staticmethod
def _to_messages(messages: list[Message]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for m in messages:
        if m.role == "user":
            out.append({"role": "user", "content": m.content})
        elif m.role == "assistant":
            blocks: list[dict[str, Any]] = []
            if m.content:
                blocks.append({"type": "text", "text": m.content})
            for tc in m.tool_calls:
                blocks.append({"type": "tool_use", "id": tc.id,
                               "name": tc.name, "input": tc.arguments})
            out.append({"role": "assistant", "content": blocks})
        else:  # résultat d'outil
            block = {"type": "tool_result", "tool_use_id": m.tool_call_id,
                     "content": m.content}
            if out and out[-1]["role"] == "user" and isinstance(out[-1]["content"], list):
                out[-1]["content"].append(block)
            else:
                out.append({"role": "user", "content": [block]})
    return out
