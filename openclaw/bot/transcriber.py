import io
import os

from faster_whisper import WhisperModel

_model: WhisperModel | None = None


def _get_model() -> WhisperModel:
    global _model
    if _model is None:
        size = os.getenv("WHISPER_MODEL_SIZE", "small")
        _model = WhisperModel(size, device="cpu", compute_type="int8")
    return _model


def transcribe(audio_bytes: bytes) -> str:
    """Transcrit des bytes audio en texte localement. L'audio ne quitte jamais le VPS."""
    model = _get_model()
    audio_stream = io.BytesIO(audio_bytes)
    segments, _ = model.transcribe(audio_stream, beam_size=5)
    return " ".join(seg.text.strip() for seg in segments).strip()
