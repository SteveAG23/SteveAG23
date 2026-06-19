import httpx
from openclaw.config.tiers import TIERS, ROUTER_MODEL, ROUTER_BASE_URL


async def call(tier: int, prompt: str, system: str = "") -> str:
    config = TIERS[tier]
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    async with httpx.AsyncClient(timeout=60.0) as client:
        resp = await client.post(
            f"{config['base_url']}/api/chat",
            json={"model": config["model"], "messages": messages, "stream": False},
        )
        resp.raise_for_status()
        return resp.json()["message"]["content"]


async def classify(text: str) -> int:
    """Classe le texte dans un tier (1-6) via le modèle routeur local."""
    system = (
        "Tu es un classificateur de routage. Classe le message utilisateur dans un tier :\n"
        "1 = données sensibles (clients, cotations, finances, code proprio, mots de passe, infos perso)\n"
        "2 = smalltalk / conversation pure / bavardage sans enjeu\n"
        "3 = instruction réelle / tâche / question nécessitant une vraie réponse (DÉFAUT)\n"
        "4 = codage lourd multi-fichiers / raisonnement technique profond\n"
        "5 = contenu de qualité critique / destiné à des clients\n"
        "6 = décision stratégique business\n\n"
        "Réponds UNIQUEMENT avec le chiffre du tier (1, 2, 3, 4, 5 ou 6). Rien d'autre."
    )

    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.post(
            f"{ROUTER_BASE_URL}/api/chat",
            json={
                "model": ROUTER_MODEL,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": text[:500]},
                ],
                "stream": False,
            },
        )
        resp.raise_for_status()
        raw = resp.json()["message"]["content"].strip()

    try:
        tier = int(raw[0])
        if tier in range(1, 7):
            return tier
    except (ValueError, IndexError):
        pass
    return 3  # défaut sur classification ambiguë
