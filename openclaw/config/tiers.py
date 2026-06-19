import os

TIERS = {
    1: {
        "name": "local_sensitive",
        "description": "Données sensibles — verrou absolu VPS, aucun appel externe",
        "provider": "ollama",
        "model": os.getenv("OLLAMA_LOCAL_MODEL", "llama3.2:3b"),
        "base_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    },
    2: {
        "name": "local_smalltalk",
        "description": "Conversation pure / smalltalk — gratuit",
        "provider": "ollama",
        "model": os.getenv("OLLAMA_LOCAL_MODEL", "llama3.2:3b"),
        "base_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    },
    3: {
        "name": "deepseek_flash",
        "description": "Instruction réelle / tâche par défaut — moteur principal",
        "provider": "deepseek",
        "model": "deepseek-chat",
        "base_url": "https://api.deepseek.com",
        "api_key_env": "DEEPSEEK_API_KEY",
    },
    4: {
        "name": "deepseek_pro",
        "description": "Codage sérieux multi-fichiers / raisonnement lourd",
        "provider": "deepseek",
        "model": "deepseek-reasoner",
        "base_url": "https://api.deepseek.com",
        "api_key_env": "DEEPSEEK_API_KEY",
        # Pour utiliser GLM-5.2 à la place, commenter les 3 lignes ci-dessus
        # et décommenter ci-dessous :
        # "provider": "glm",
        # "model": "glm-z1-flash",
        # "base_url": "https://open.bigmodel.cn/api/paas/v4/",
        # "api_key_env": "GLM_API_KEY",
    },
    5: {
        "name": "claude_sonnet",
        "description": "Qualité critique / customer-facing — utiliser avec parcimonie",
        "provider": "anthropic",
        "model": "claude-sonnet-4-6",
        "api_key_env": "ANTHROPIC_API_KEY",
    },
    6: {
        "name": "claude_opus",
        "description": "Décision stratégique business UNIQUEMENT — jamais par escalade",
        "provider": "anthropic",
        "model": "claude-opus-4-8",
        "api_key_env": "ANTHROPIC_API_KEY",
    },
}

ESCALATION_CEILING = 5  # Sonnet — escalade ne dépasse jamais ce tier
OPUS_TIER = 6           # Opus uniquement via gate explicite, jamais par escalade

ROUTER_MODEL = os.getenv("OLLAMA_ROUTER_MODEL", "llama3.2:3b")
ROUTER_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
