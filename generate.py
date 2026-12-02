
import os
import re
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
TOPICS_FILE = Path(os.getenv("TOPICS_FILE", "topics.txt"))
DRAFTS_DIR = Path(os.getenv("DRAFTS_DIR", "drafts"))

PROMPT = """
You are a careful research-oriented content writer.

Write a useful, original first-draft article about this topic:
{topic}

Requirements:
- Use a clear title and informative headings.
- Give practical, actionable advice.
- Do not invent statistics, prices, product features, quotes, or sources.
- If a fact needs current verification, mark it [VERIFY].
- Do not pretend you have tested a product or service.
- Avoid exaggerated claims and keyword stuffing.
- Include a short conclusion.
- This is an unpublished draft, not verified research.
"""

def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "article"

def generate_article(topic):
    response = requests.post(
        f"{OLLAMA_HOST.rstrip('/')}/api/generate",
        json={
            "model": MODEL,
            "prompt": PROMPT.format(topic=topic),
            "stream": False
        },
        timeout=600
    )
    response.raise_for_status()
    return response.json()["response"]

def main():
    if not TOPICS_FILE.exists():
        print(f"Missing topic file: {TOPICS_FILE}")
        return

    topics = [
        line.strip()
        for line in TOPICS_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]

    if not topics:
        print("No topics found.")
        return

    DRAFTS_DIR.mkdir(parents=True, exist_ok=True)

    for topic in topics:
        output_file = DRAFTS_DIR / f"{slugify(topic)}.md"

        if output_file.exists():
            print(f"Skipping existing draft: {output_file}")
            continue

        print(f"Generating: {topic}")

        try:
            article = generate_article(topic)
            content = (
                f"# {topic}\n\n"
                f"> Status: AI-generated draft. Fact-check before publication.\n\n"
                f"{article.strip()}\n"
            )
            output_file.write_text(content, encoding="utf-8")
            print(f"Saved: {output_file}")
        except requests.RequestException as error:
            print(f"Ollama connection/API error: {error}")
            break
        except (KeyError, ValueError) as error:
            print(f"Unexpected Ollama response: {error}")
            break

if __name__ == "__main__":
    main()
