# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.2 — page 123

from openai import OpenAI

client = OpenAI()  # lit OPENAI_API_KEY

response = client.responses.create(
    model="gpt-6.2-sol",
    instructions="Tu es un enseignant en réseaux, clair et concis.",
    input="Explique le rôle du DNS en trois phrases.",
)

print(response.output_text)
print(response.usage.input_tokens, response.usage.output_tokens)
