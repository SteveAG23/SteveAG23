import os


def allowed_chat_id() -> int:
    return int(os.getenv("TELEGRAM_ALLOWED_CHAT_ID", "0"))


def is_allowed(chat_id: int) -> bool:
    return chat_id == allowed_chat_id()
