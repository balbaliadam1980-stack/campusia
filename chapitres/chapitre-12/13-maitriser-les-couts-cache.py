# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.7 — page 127

rep = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=1024,
    system=[
        {"type": "text", "text": "Tu es le tuteur du cours de SQL."},
        {"type": "text", "text": TEXTE_INTEGRAL_DU_COURS,   # long
         "cache_control": {"type": "ephemeral"}},
    ],
    messages=[{"role": "user", "content": "Qu'est-ce que HAVING ?"}],
)
print(rep.usage.cache_creation_input_tokens,   # écriture en cache
      rep.usage.cache_read_input_tokens)       # lecture en cache
