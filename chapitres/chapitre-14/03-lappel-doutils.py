# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 14, section 14.1 — page 147

from openai import OpenAI

client = OpenAI()
tools = [{"type": "function", "name": "compute_grade",
          "description": "Calcule une moyenne pondérée sur 20.",
          "parameters": SCHEMA_MOYENNE}]   # même dictionnaire que l'input_schema
entree = [{"role": "user", "content": "J'ai 12 (coef 1), 15 (coef 2)... ?"}]
rep = client.responses.create(model="gpt-6.2-sol", tools=tools, input=entree)

for item in rep.output:
    if item.type == "function_call":
        args = json.loads(item.arguments)
        entree.append(item)                        # l'appel lui-même
        entree.append({"type": "function_call_output", "call_id": item.call_id,
                       "output": json.dumps(compute_grade(**args))})

rep = client.responses.create(model="gpt-6.2-sol", tools=tools, input=entree)
print(rep.output_text)
