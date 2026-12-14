# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.7 — page 128

lot = client.messages.batches.create(requests=[
    {"custom_id": f"chap-{i}",
     "params": {"model": "claude-haiku-5-5", "max_tokens": 1024,
              "messages": [{"role": "user", "content": f"Résume : {t}"}]}}
    for i, t in enumerate(chapitres)
])
print(lot.id, lot.processing_status)  # on consulte ensuite les résultats
