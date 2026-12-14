# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.2 — page 175
# Extrait du fichier campusia/llm/base.py de l’application CampusIA (racine du dépôt)

class LLMProvider(Protocol):
    name: str

    def chat(self, request: ChatRequest) -> ChatResponse:
        ...

class ProviderError(RuntimeError):
    """Erreur normalisée (quota, réseau, réponse invalide...)."""
