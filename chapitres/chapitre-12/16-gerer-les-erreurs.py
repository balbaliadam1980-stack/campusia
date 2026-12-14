# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.9 — page 129

import anthropic

client = anthropic.Anthropic(max_retries=3, timeout=60.0)
try:
    rep = client.messages.create(...)
except anthropic.RateLimitError:
    ...  # quota dépassé : différer ou basculer
except anthropic.APIConnectionError:
    ...  # problème réseau
except anthropic.APIStatusError as e:
    print(e.status_code, e.message)
