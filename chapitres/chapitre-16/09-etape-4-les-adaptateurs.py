# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.4 — page 177
# Extrait du fichier campusia/llm/anthropic_provider.py de l’application CampusIA (racine du dépôt)

    try:
    resp = self.client.messages.create(**kwargs)
except Exception as exc:  # erreurs réseau, 429, 529...
    raise ProviderError(f"Anthropic : {exc}") from exc

text_parts, calls = [], []
for block in resp.content:
    if block.type == "text":
        text_parts.append(block.text)
    elif block.type == "tool_use":
        calls.append(ToolCall(id=block.id, name=block.name, arguments=dict(block.input)))
