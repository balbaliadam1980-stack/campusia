# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.5 — page 179
# Extrait du fichier campusia/llm/router.py de l’application CampusIA (racine du dépôt)

def chat(self, request: ChatRequest) -> ChatResponse:
    self._apply_budget(request)
    errors: list[str] = []
    for provider in self.providers:
        for attempt in range(self.retries):
            try:
                resp = provider.chat(request)
                tracker.add(resp.model, resp.usage)
                return resp
            except ProviderError as exc:
                errors.append(f"{provider.name}#{attempt + 1}: {exc}")
                time.sleep(min(0.2 * 2 ** attempt, 2.0))
    raise ProviderError("Tous les fournisseurs ont échoué : " + " | ".join(errors))
