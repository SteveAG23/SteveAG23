from openclaw.config.tiers import TIERS
from openclaw.llm import ollama_client, deepseek_client, anthropic_client, glm_client


async def call(tier: int, prompt: str, system: str = "") -> str:
    provider = TIERS[tier]["provider"]

    if provider == "ollama":
        return await ollama_client.call(tier, prompt, system)
    elif provider == "deepseek":
        return await deepseek_client.call(tier, prompt, system)
    elif provider == "anthropic":
        return await anthropic_client.call(tier, prompt, system)
    elif provider == "glm":
        return await glm_client.call(tier, prompt, system)
    else:
        raise ValueError(f"Provider inconnu : {provider}")
