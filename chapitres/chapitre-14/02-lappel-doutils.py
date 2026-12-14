# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 14, section 14.1 — page 146

import json
from anthropic import Anthropic

client = Anthropic()
tools = [{
    "name": "compute_grade",
    "description": "Calcule une moyenne pondérée sur 20.",
    "input_schema": {
        "type": "object",
        "properties": {
            "notes": {"type": "array", "items": {"type": "number"}},
           "coefficients": {"type": "array", "items": {"type": "number"}},
        },
        "required": ["notes", "coefficients"],
    },
}]

def compute_grade(notes, coefficients):
    m = sum(n * c for n, c in zip(notes, coefficients)) / sum(coefficients)
    return {"moyenne": round(m, 2)}

messages = [{"role": "user",
             "content": "J'ai 12 (coef 1), 15 (coef 2) et 9 (coef 3). Ma moyenne ?"}]

while True:
    rep = client.messages.create(model="claude-sonnet-5-5", max_tokens=1024,
                                 tools=tools, messages=messages)
    if rep.stop_reason != "tool_use":
        print(rep.content[-1].text)
        break
    messages.append({"role": "assistant", "content": rep.content})
    resultats = []
    for bloc in rep.content:
        if bloc.type == "tool_use":
            sortie = compute_grade(**bloc.input)
            resultats.append({"type": "tool_result", "tool_use_id": bloc.id,
                              "content": json.dumps(sortie)})
    messages.append({"role": "user", "content": resultats})
