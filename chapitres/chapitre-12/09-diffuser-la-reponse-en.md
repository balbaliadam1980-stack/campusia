# OpenAI
stream = client.responses.create(
    model="gpt-6.2-sol", input="Raconte l'histoire d'Internet.", stream=True)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
