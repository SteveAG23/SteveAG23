from openclaw.llm import client_factory
from openclaw.config.tiers import ESCALATION_CEILING, OPUS_TIER, TIERS
from openclaw.router import decision_log


def _is_valid(response: str) -> bool:
    """Réponse valide : non vide et sans signal d'erreur."""
    if not response or len(response.strip()) < 3:
        return False
    error_signals = ["error", "exception", "traceback", "timeout", "rate limit", "503", "502"]
    lower = response.lower()
    return not any(sig in lower for sig in error_signals)


async def execute(tier: int, prompt: str, system: str = "") -> str:
    """
    Exécute au tier demandé.

    Cascade d'escalade :
    - 1 tentative au tier N
    - 1 retry au tier N (même tier)
    - Escalade vers tier N+1
    - Plafond dur : ESCALATION_CEILING (Sonnet, tier 5)
    - Opus (tier 6) JAMAIS atteint par escalade
    """
    # Opus ne peut pas être atteint par escalade — on plafonne
    if tier > ESCALATION_CEILING:
        # Appel direct au tier 6 sans logique d'escalade
        config = TIERS[tier]
        response = await client_factory.call(tier, prompt, system)
        decision_log.log(
            input_text=prompt,
            tier=tier,
            model=config["model"],
            escalation_count=0,
            reason="opus_gate_direct",
        )
        return response

    current_tier = tier
    escalation_count = 0

    while current_tier <= ESCALATION_CEILING:
        config = TIERS[current_tier]

        for attempt in range(2):  # tentative + 1 retry
            try:
                response = await client_factory.call(current_tier, prompt, system)
                if _is_valid(response):
                    decision_log.log(
                        input_text=prompt,
                        tier=current_tier,
                        model=config["model"],
                        escalation_count=escalation_count,
                        reason="success" if attempt == 0 else "retry_success",
                    )
                    return response
                # Réponse invalide → log + retry
                decision_log.log(
                    input_text=prompt,
                    tier=current_tier,
                    model=config["model"],
                    escalation_count=escalation_count,
                    reason=f"attempt_{attempt}_invalid_response",
                )
            except Exception as exc:
                decision_log.log(
                    input_text=prompt,
                    tier=current_tier,
                    model=config["model"],
                    escalation_count=escalation_count,
                    reason=f"attempt_{attempt}_error:{type(exc).__name__}",
                )

        # Les deux tentatives ont échoué — escalade
        if current_tier >= ESCALATION_CEILING:
            break
        current_tier += 1
        escalation_count += 1

    return "Je rencontre des difficultés techniques. Réessaie dans un moment. 🔧"
