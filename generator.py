import os
import requests

SYSTEM_PROMPT = (
    "You are a careful editorial assistant. Write a genuinely useful first draft. "
    "Do not invent statistics, prices, product capabilities, citations, quotations, "
    "or first-hand experience. Mark claims needing current checking as [VERIFY]. "
    "Avoid keyword stuffing, repetitive filler, and unsupported superlatives. "
    "Use a concise introduction, descriptive headings, practical steps, limitations, "
    "and a short conclusion. Do not include fabricated sources."
)

def generate_article(topic: str) -> str:
    provider = os.getenv("AI_PROVIDER", "openai_compatible").lower()
    base_url = os.getenv("AI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("AI_MODEL", "gpt-4.1-mini")
    api_key = os.getenv("AI_API_KEY", "")

    if provider == "ollama":
        response = requests.post(
            f"{base_url}/api/chat",
            json={"model": model, "stream": False, "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Draft an article about: {topic}"}
            ]},
            timeout=600
        )
        response.raise_for_status()
        return response.json()["message"]["content"]

    if not api_key or api_key == "replace_me":
        raise RuntimeError("Set AI_API_KEY in your environment before generating drafts.")

    response = requests.post(
        f"{base_url}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={"model": model, "temperature": 0.4, "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Draft an article about: {topic}"}
        ]},
        timeout=180
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]
