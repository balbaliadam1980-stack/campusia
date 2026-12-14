# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 15, section 15.5 — page 165
# Extrait du fichier campusia/llm/base.py de l’application CampusIA (racine du dépôt)

@dataclass
class ToolSpec:
    name: str
    description: str
    parameters: dict[str, Any]       # schéma JSON

@dataclass
class ToolCall:
    id: str
    name: str
    arguments: dict[str, Any]

@dataclass
class Message:
    role: Role                        # "user" | "assistant" | "tool"
    content: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    tool_call_id: str | None = None   # renseigné pour role == "tool"

@dataclass
class ChatResponse:
    text: str
    tool_calls: list[ToolCall]
    usage: Usage
    model: str
    provider: str
    stop_reason: str = "end"
