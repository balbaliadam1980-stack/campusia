# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.2 — page 122

from anthropic import Anthropic

client = Anthropic()  # lit ANTHROPIC_API_KEY

message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    system="Tu es un enseignant en réseaux, clair et concis.",
    messages=[
        {"role": "user", "content": "Explique le rôle du DNS en trois phrases."}
    ],
)

print(message.content[0].text)
print(message.usage.input_tokens, message.usage.output_tokens)
