import logging
import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters

from openclaw.bot.filters import is_allowed
from openclaw.bot.transcriber import transcribe
from openclaw.router.cascade import classify
from openclaw.router.escalation import execute

load_dotenv()

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def _is_allowed(update: Update) -> bool:
    return update.effective_chat is not None and is_allowed(update.effective_chat.id)


async def _handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not _is_allowed(update):
        return  # Silence total pour les chats non autorisés

    text = (update.message.text or "").strip()
    if not text:
        return

    tier = await classify(text)
    logger.info("text → tier %d", tier)
    reply = await execute(tier, text)
    await update.message.reply_text(reply[:4096])


async def _handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not _is_allowed(update):
        return

    await update.message.reply_text("🎙 Transcription en cours…")

    voice = update.message.voice
    tg_file = await context.bot.get_file(voice.file_id)
    audio_bytes = bytes(await tg_file.download_as_bytearray())

    text = transcribe(audio_bytes)
    if not text:
        await update.message.reply_text("Transcription vide, peux-tu réessayer ?")
        return

    logger.info("voice transcribed (%d chars)", len(text))
    tier = await classify(text)
    logger.info("voice → tier %d", tier)
    reply = await execute(tier, text)

    preview = text[:80] + ("…" if len(text) > 80 else "")
    await update.message.reply_text(f"[🎙 _{preview}_]\n\n{reply}"[:4096], parse_mode="Markdown")


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN non défini dans .env")
    if not _ALLOWED_CHAT_ID:
        raise RuntimeError("TELEGRAM_ALLOWED_CHAT_ID non défini dans .env")

    app = Application.builder().token(token).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, _handle_text))
    app.add_handler(MessageHandler(filters.VOICE, _handle_voice))

    logger.info("OpenClaw bot démarré (chat_id autorisé : %d)", _ALLOWED_CHAT_ID)
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
