import os
import pytest

# Env minimale pour les tests — aucune vraie clé requise
os.environ.setdefault("TELEGRAM_ALLOWED_CHAT_ID", "123456")
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")
os.environ.setdefault("DEEPSEEK_API_KEY", "test-key")
os.environ.setdefault("GLM_API_KEY", "test-key")
os.environ.setdefault("OLLAMA_BASE_URL", "http://localhost:11434")
os.environ.setdefault("OLLAMA_ROUTER_MODEL", "llama3.2:3b")
os.environ.setdefault("OLLAMA_LOCAL_MODEL", "llama3.2:3b")
os.environ.setdefault("WHISPER_MODEL_SIZE", "small")
os.environ.setdefault("LOG_DIR", "/tmp/openclaw_test_logs")
