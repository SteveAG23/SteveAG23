import os
import anthropic
from openclaw.config.tiers import TIERS

_client: anthropic.Anthropic | None = None


def _get_client() -> anthropic.Anthropic:
    global _client
    if _client is None:
        _client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY", ""))
    return _client


async def call(tier: int, prompt: str, system: str = "") -> str:
    config = TIERS[tier]
    client = _get_client()

    kwargs: dict = {
        "model": config["model"],
        "max_tokens": 4096,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        kwargs["system"] = system

    response = client.messages.create(**kwargs)
    return response.content[0].text
