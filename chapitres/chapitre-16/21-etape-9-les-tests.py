# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.9 — page 184
# Extrait du fichier tests/test_sdk_reels.py de l’application CampusIA (racine du dépôt)

def _client_http(reponse: dict, capture: list, mod=httpx):
    """Client HTTP simulé ; le SDK Anthropic 2.x exige httpx2, le SDK OpenAI httpx."""
    def handler(request):
        capture.append((request.url.path, json.loads(request.content)))
        return mod.Response(200, json=reponse)
    return mod.Client(transport=mod.MockTransport(handler))

def test_sdk_openai_reel_api_responses():
    openai = pytest.importorskip("openai")
    capture = []
    rep = {...}  # réponse « function_call » au format de l'API Responses
    client = openai.OpenAI(api_key="test", http_client=_client_http(rep, capture))
    out = OpenAIProvider(client=client).chat(
        ChatRequest(system="Tu es tuteur.", messages=[Message("user", "TCP ?")], tools=[OUTIL]))
    chemin, corps = capture[0]
    assert chemin.endswith("/responses") and corps["instructions"] == "Tu es tuteur."
    assert out.tool_calls[0].id == "call_1" and out.usage.output_tokens == 12
