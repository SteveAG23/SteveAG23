import json
import os
import hashlib
import datetime

LOG_DIR = os.getenv("LOG_DIR", "logs")


def _log_path() -> str:
    os.makedirs(LOG_DIR, exist_ok=True)
    return os.path.join(LOG_DIR, "decisions.jsonl")


def log(input_text: str, tier: int, model: str, escalation_count: int, reason: str) -> None:
    entry = {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "input_hash": hashlib.sha256(input_text.encode()).hexdigest()[:12],
        "tier": tier,
        "model": model,
        "escalation_count": escalation_count,
        "reason": reason,
    }
    with open(_log_path(), "a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
