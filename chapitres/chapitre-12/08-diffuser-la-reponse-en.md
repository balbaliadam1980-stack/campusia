# Claude
with client.messages.stream(
    model="claude-sonnet-5-5", max_tokens=1024,
    messages=[{"role": "user", "content": "Raconte l'histoire d'Internet."}],
) as stream:
    for texte in stream.text_stream:
        print(texte, end="", flush=True)
    final = stream.get_final_message()   # message complet et consommation
