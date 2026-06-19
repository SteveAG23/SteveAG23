import os
import httpx
from openclaw.config.tiers import TIERS


async def call(tier: int, prompt: str, system: str = "") -> str:
    config = TIERS[tier]
    api_key = os.getenv(config.get("api_key_env", "GLM_API_KEY"), "")
    if not api_key:
        raise RuntimeError("Variable d'env manquante : GLM_API_KEY")

    base_url = config.get("base_url", "https://open.bigmodel.cn/api/paas/v4/")
    model = config["model"]

    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    async with httpx.AsyncClient(timeout=120.0) as client:
        resp = await client.post(
            f"{base_url}chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={"model": model, "messages": messages},
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
