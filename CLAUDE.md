# OpenClaw — Agent orchestrator (holding ASMA)

## What this is
OpenClaw is a Telegram-controlled multi-agent orchestrator.
Messages arrive via Telegram (text or voice) and are routed through a cost-aware cascade to the appropriate LLM.
Audio is transcribed locally via Whisper. Sensitive data never leaves the VPS.

## Quick start
```bash
cp .env.example .env
# Fill .env with your real API keys
bash scripts/setup_ollama.sh          # Install Ollama + pull router model
pip install -r requirements.txt
python -m openclaw.bot.handler         # Start the bot
```

## Running tests
```bash
pytest openclaw/tests/ -v
```

## Key conventions
- Never hardcode API keys. All secrets go in `.env` (gitignored).
- Audio stays on VPS — transcribed in memory by Whisper, never sent out.
- Sensitive data (clients, cotations, finances, code proprio) → LOCAL only, verrou absolu.
- The escalation ceiling is Sonnet (tier 5). Opus is never reached by escalation.
- Every routing decision is logged to `logs/decisions.jsonl`.

## Tier cascade
| Tier | Use case | Provider | Model |
|------|----------|----------|-------|
| 1 | Données sensibles | Ollama (local) | see `openclaw/config/tiers.py` |
| 2 | Smalltalk / conversation pure | Ollama (local) | see `openclaw/config/tiers.py` |
| 3 | Instruction réelle (DÉFAUT) | DeepSeek | `deepseek-chat` |
| 4 | Codage lourd / raisonnement | DeepSeek Reasoner | `deepseek-reasoner` |
| 5 | Qualité critique | Anthropic | `claude-sonnet-4-6` |
| 6 | Décision stratégique business | Anthropic | `claude-opus-4-8` |

Escalade : N → retry → N+1 → plafond = Sonnet. Opus déclenché uniquement par gate explicite (mots-clés stratégiques).

## Environment variables required
See `.env.example`.

## Branch conventions
- Feature work: `feat/<name>`
- Always run `pytest openclaw/tests/ -v` before pushing
- Never commit `.env`
