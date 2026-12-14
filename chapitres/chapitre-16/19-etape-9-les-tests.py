# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.9 — page 183
# Extrait du fichier tests/test_campusia.py de l’application CampusIA (racine du dépôt)

class Panne:
    name = "panne"

    def chat(self, request):
        raise ProviderError("503 surcharge")

def test_routeur_bascule_sur_le_secours():
    router = LLMRouter([Panne(), MockProvider()], retries=1)
    resp = router.chat(ChatRequest(system="s", messages=[Message("user", "bonjour")]))
    assert resp.provider == "mock"
