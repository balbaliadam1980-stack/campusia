# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.8 — page 181
# Extrait du fichier campusia/agent.py de l’application CampusIA (racine du dépôt)

def run(self, question: str, history: list[Message] | None = None,
        tier: str = "chat") -> AgentResult:
    messages = list(history or []) + [Message("user", mask_pii(question))]
    self.tools.last_sources = []
    usage, cost, models = Usage(), 0.0, []
    for step in range(1, settings.max_agent_steps + 1):
        ...
