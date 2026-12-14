# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 16, section 16.1 — page 174
# Extrait du fichier campusia/config.py de l’application CampusIA (racine du dépôt)

@dataclass
class Settings:
    provider: str = field(default_factory=lambda: _env("CAMPUSIA_PROVIDER", "mock"))
    fallback_provider: str = field(default_factory=lambda: _env("CAMPUSIA_FALLBACK", "mock"))

    anthropic_chat_model: str = field(default_factory=lambda: _env("ANTHROPIC_CHAT_MODEL", "claude-sonnet-5-5"))
    anthropic_fast_model: str = field(default_factory=lambda: _env("ANTHROPIC_FAST_MODEL", "claude-haiku-5-5"))
    anthropic_expert_model: str = field(default_factory=lambda: _env("ANTHROPIC_EXPERT_MODEL", "claude-opus-5-5"))
    openai_chat_model: str = field(default_factory=lambda: _env("OPENAI_CHAT_MODEL", "gpt-6.2-sol"))
    openai_fast_model: str = field(default_factory=lambda: _env("OPENAI_FAST_MODEL", "gpt-6-luna"))
    openai_expert_model: str = field(default_factory=lambda: _env("OPENAI_EXPERT_MODEL", "gpt-6.2-astra"))

    max_tokens: int = field(default_factory=lambda: int(_env("CAMPUSIA_MAX_TOKENS", "2048")))
    max_agent_steps: int = field(default_factory=lambda: int(_env("CAMPUSIA_MAX_STEPS", "6")))
    corpus_dir: Path = ...
    chunk_size: int = 700
    chunk_overlap: int = 120
    top_k: int = 4
    monthly_budget_usd: float = ...
