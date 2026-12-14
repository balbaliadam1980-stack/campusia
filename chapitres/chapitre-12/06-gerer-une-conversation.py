# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.3 — page 124

historique = []

def discuter(question: str) -> str:
    historique.append({"role": "user", "content": question})
    rep = client.messages.create(
        model="claude-sonnet-5-5", max_tokens=1024,
        system="Tu es un tuteur en bases de données.",
        messages=historique,
    )
    texte = rep.content[0].text
    historique.append({"role": "assistant", "content": texte})
    return texte

print(discuter("Qu'est-ce qu'une clé étrangère ?"))
print(discuter("Donne-moi un exemple en SQL."))  # le modèle sait de quoi on parle
