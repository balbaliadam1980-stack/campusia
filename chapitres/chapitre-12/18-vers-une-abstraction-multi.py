# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 12, section 12.12 — page 130
# Extrait du fichier campusia/llm/base.py de l’application CampusIA (racine du dépôt)

@dataclass
class ChatRequest:
    system: str
    messages: list[Message]
    tools: list[ToolSpec] = field(default_factory=list)
    tier: Tier = "chat"            # fast | chat | expert
    max_tokens: int = 2048
    force_tool: str | None = None
