import re
from openclaw.llm import ollama_client

# Patterns déclenchant le verrou données sensibles (tier 1)
_SENSITIVE_PATTERNS = [
    r"\bclient[s]?\b",
    r"\bcotation[s]?\b",
    r"\bdevis\b",
    r"\bfinance[s]?\b",
    r"\bfinancier\b",
    r"\bcomptabilit[eé]\b",
    r"\bcompta\b",
    r"\bfacture[s]?\b",
    r"\bcontrat[s]?\b",
    r"\bpassword\b",
    r"\bmot de passe\b",
    r"\bsecret[s]?\b",
    r"\btoken[s]?\b",
    r"\bcredential[s]?\b",
    r"\bapi.?key\b",
    r"\bcode propri[eé]taire\b",
    r"\bcode source\b",
    r"\bchiffre d.affaires\b",
    r"\bprospect[s]?\b",
    r"\bRIB\b",
    r"\bIBAN\b",
    r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b",  # carte bancaire
]
_SENSITIVE_RE = re.compile("|".join(_SENSITIVE_PATTERNS), re.IGNORECASE)

# Mots-clés déclenchant le gate Opus (tier 6)
_OPUS_GATE_PATTERNS = [
    r"\bd[eé]cision strat[eé]gique\b",
    r"\bstrat[eé]gie d.entreprise\b",
    r"\bstrat[eé]gie ASMA\b",
    r"\bpivot\b",
    r"\blev[eé]e de fonds\b",
    r"\bpartenariat strat[eé]gique\b",
    r"\bplan business\b",
    r"\bbusiness plan\b",
    r"\borientation strat[eé]gique\b",
]
_OPUS_GATE_RE = re.compile("|".join(_OPUS_GATE_PATTERNS), re.IGNORECASE)


def is_sensitive(text: str) -> bool:
    return bool(_SENSITIVE_RE.search(text))


def is_opus_gate(text: str) -> bool:
    return bool(_OPUS_GATE_RE.search(text))


async def classify(text: str) -> int:
    """
    Détermine le tier d'un message.
    La classification elle-même est toujours locale (pas de fuite externe).

    Priorités :
    1. Données sensibles → tier 1 (verrou local, sans appel LLM externe)
    2. Gate Opus → tier 6 (décision stratégique business)
    3. Sinon → Ollama local classe dans les tiers 2-5
    """
    if is_sensitive(text):
        return 1

    if is_opus_gate(text):
        return 6

    return await ollama_client.classify(text)
