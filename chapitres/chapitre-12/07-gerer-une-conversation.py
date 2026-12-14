# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.3 — page 124

r1 = client.responses.create(model="gpt-6.2-sol",
                             input="Qu'est-ce qu'une clé étrangère ?")
r2 = client.responses.create(model="gpt-6.2-sol",
                             input="Donne-moi un exemple en SQL.",
                             previous_response_id=r1.id)
