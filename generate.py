from pathlib import Path
from dotenv import load_dotenv
import os
from src.generator import generate_article

load_dotenv()

topics_path = Path(os.getenv("TOPICS_FILE", "topics.txt"))
drafts_dir = Path(os.getenv("DRAFTS_DIR", "drafts"))
limit = int(os.getenv("MAX_ARTICLES_PER_RUN", "2"))

def slugify(value: str) -> str:
    import re
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-") or "draft"

def main():
    if not topics_path.exists():
        raise SystemExit(f"Topic file not found: {topics_path}")
    topics = [x.strip() for x in topics_path.read_text(encoding="utf-8").splitlines()
              if x.strip() and not x.lstrip().startswith("#")]
    drafts_dir.mkdir(parents=True, exist_ok=True)
    made = 0
    for topic in topics:
        if made >= limit:
            break
        target = drafts_dir / f"{slugify(topic)}.md"
        if target.exists():
            print(f"Skipping existing draft: {target}")
            continue
        print(f"Drafting: {topic}")
        article = generate_article(topic)
        target.write_text(
            f"# {topic}\n\n> **Editorial status:** AI draft — verify all facts and links before publication.\n\n{article.strip()}\n",
            encoding="utf-8"
        )
        print(f"Saved {target}")
        made += 1
    print(f"Created {made} draft(s).")

if __name__ == "__main__":
    main()
