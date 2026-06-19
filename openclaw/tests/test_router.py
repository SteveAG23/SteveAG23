"""
Tests unitaires OpenClaw — 10 cas couvrant :
- Les 6 tiers de la cascade
- L'escalade (chain + plafond Sonnet)
- Le gate Opus (jamais par escalade)
- Le filtre chat_id
- La transcription voix
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from openclaw.config.tiers import ESCALATION_CEILING, OPUS_TIER
from openclaw.router.cascade import classify, is_sensitive, is_opus_gate
from openclaw.router.escalation import execute


# ─────────────────────────────────────────────
# TIER 1 — Données sensibles → local uniquement
# ─────────────────────────────────────────────
@pytest.mark.asyncio
async def test_tier1_sensitive_stays_local():
    """Données sensibles : détectées par regex, LLM externe jamais appelé."""
    with patch("openclaw.router.cascade.ollama_client.classify") as mock_llm:
        tier = await classify("voici les cotations de notre client principal ce mois-ci")
        mock_llm.assert_not_called()  # Regex doit court-circuiter le LLM
    assert tier == 1


# ─────────────────────────────────────────
# TIER 2 — Smalltalk → Ollama local gratuit
# ─────────────────────────────────────────
@pytest.mark.asyncio
async def test_tier2_smalltalk():
    """Smalltalk route vers tier 2 (Ollama local)."""
    with patch("openclaw.router.cascade.ollama_client.classify", new_callable=AsyncMock) as mock:
        mock.return_value = 2
        tier = await classify("Hey, comment tu vas aujourd'hui ?")
    assert tier == 2


# ─────────────────────────────────────────────────
# TIER 3 — Instruction réelle → DeepSeek (défaut)
# ─────────────────────────────────────────────────
@pytest.mark.asyncio
async def test_tier3_default_instruction():
    """Instruction réelle → tier 3 (DeepSeek Chat, moteur par défaut)."""
    with patch("openclaw.router.cascade.ollama_client.classify", new_callable=AsyncMock) as mock:
        mock.return_value = 3
        tier = await classify("Résume-moi les avantages de FastAPI vs Flask")
    assert tier == 3


# ─────────────────────────────────────────────────────────────
# TIER 4 — Codage lourd multi-fichiers → DeepSeek Reasoner
# ─────────────────────────────────────────────────────────────
@pytest.mark.asyncio
async def test_tier4_heavy_coding():
    """Codage sérieux → tier 4 (DeepSeek Reasoner)."""
    with patch("openclaw.router.cascade.ollama_client.classify", new_callable=AsyncMock) as mock:
        mock.return_value = 4
        tier = await classify(
            "Refactorise les 12 fichiers de mon API pour passer à une architecture hexagonale"
        )
    assert tier == 4


# ──────────────────────────────────────────────────────────
# TIER 5 — Qualité critique → Claude Sonnet (avec parcimonie)
# ──────────────────────────────────────────────────────────
@pytest.mark.asyncio
async def test_tier5_quality_critical():
    """Contenu customer-facing → tier 5 (Sonnet)."""
    with patch("openclaw.router.cascade.ollama_client.classify", new_callable=AsyncMock) as mock:
        mock.return_value = 5
        tier = await classify("Rédige un email de proposition commerciale pour un grand compte")
    assert tier == 5


# ─────────────────────────────────────────────────────────────────
# TIER 6 — Gate Opus (décision stratégique, JAMAIS par escalade)
# ─────────────────────────────────────────────────────────────────
@pytest.mark.asyncio
async def test_tier6_opus_gate_direct():
    """Décision stratégique → tier 6 via gate regex, LLM classifier pas appelé."""
    with patch("openclaw.router.cascade.ollama_client.classify") as mock_llm:
        tier = await classify(
            "Quelle devrait être la stratégie d'entreprise ASMA pour les 3 prochaines années ?"
        )
        mock_llm.assert_not_called()
    assert tier == 6


# ────────────────────────────────────────────────────────────────────
# ESCALADE — chaîne : tier 3 échoue → retry → monte au tier 4
# ────────────────────────────────────────────────────────────────────
@pytest.mark.asyncio
async def test_escalation_chain():
    """Échec au tier 3 (2 tentatives) → escalade vers tier 4 qui réussit."""
    call_log = []

    async def failing_then_success(tier, prompt, system=""):
        call_log.append(tier)
        if tier < 4:
            raise RuntimeError("erreur simulée")
        return "réponse réussie au tier 4"

    with patch("openclaw.router.escalation.client_factory.call", side_effect=failing_then_success):
        result = await execute(tier=3, prompt="test escalade")

    assert result == "réponse réussie au tier 4"
    assert call_log.count(3) == 2  # 1 tentative + 1 retry au tier 3
    assert 4 in call_log


# ────────────────────────────────────────────────────────────────────
# PLAFOND — escalade ne dépasse jamais Sonnet (tier 5), Opus intact
# ────────────────────────────────────────────────────────────────────
@pytest.mark.asyncio
async def test_escalation_ceiling_never_reaches_opus():
    """L'escalade s'arrête à Sonnet (tier 5), ne touche jamais Opus (tier 6)."""
    tiers_called = []

    async def always_fail(tier, prompt, system=""):
        tiers_called.append(tier)
        raise RuntimeError("toujours en échec")

    with patch("openclaw.router.escalation.client_factory.call", side_effect=always_fail):
        result = await execute(tier=3, prompt="test plafond")

    assert OPUS_TIER not in tiers_called, "Opus ne doit jamais être atteint par escalade"
    assert max(tiers_called) <= ESCALATION_CEILING
    assert "difficultés techniques" in result.lower()


# ──────────────────────────────────────────────────────────────
# FILTRE CHAT_ID — messages non autorisés ignorés en silence
# ──────────────────────────────────────────────────────────────
def test_chat_id_filter_blocks_unknown():
    """Le bot répond uniquement à TELEGRAM_ALLOWED_CHAT_ID, silence total sinon."""
    import os
    os.environ["TELEGRAM_ALLOWED_CHAT_ID"] = "123456"

    # On importe le module de filtre seul (sans dépendance Telegram)
    from openclaw.bot.filters import is_allowed

    assert is_allowed(123456) is True
    assert is_allowed(999999) is False
    assert is_allowed(0) is False


# ─────────────────────────────────────────────────────────────
# TRANSCRIPTION VOIX — bytes audio → texte (Whisper mocké)
# ─────────────────────────────────────────────────────────────
def test_voice_transcription_returns_text():
    """Bytes audio (Whisper mocké) produisent du texte non vide."""
    mock_segment = MagicMock()
    mock_segment.text = "Bonjour, voici ma demande vocale"

    with patch("openclaw.bot.transcriber.WhisperModel") as MockWhisper:
        instance = MockWhisper.return_value
        instance.transcribe.return_value = ([mock_segment], MagicMock())

        import openclaw.bot.transcriber as t
        t._model = None  # Force rechargement

        from openclaw.bot.transcriber import transcribe
        result = transcribe(b"fake_audio_bytes")

    assert result == "Bonjour, voici ma demande vocale"
    assert len(result) > 0
