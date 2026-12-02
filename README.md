# AutoIncome AI

An AI-assisted publishing workflow for creating useful, fact-checkable content drafts.

## What this project does
- Reads ideas from `topics.txt`
- Uses an AI provider to create draft articles
- Saves drafts as Markdown
- Runs on a schedule through GitHub Actions when configured

## What it does not do
It does not guarantee revenue, create instant traffic, or operate with literally zero oversight. Affiliate applications, disclosures, fact-checking, legal compliance, and content quality require human responsibility.

## Setup
1. Add the repository secrets described in `.env.example` only if using a hosted AI API.
2. Configure the workflow in `.github/workflows/draft.yml`.
3. Review generated drafts in `drafts/` before publishing.
4. Add current, reliable sources and verify all claims before publication.

## Local run
Python 3.10+:
```bash
pip install -r requirements.txt
python generate.py
```

By default this project uses the OpenAI-compatible API settings in `.env.example`. You must provide your own API key; API usage may incur charges. To avoid unexpected costs, set a strict provider spending limit. A local Ollama option is also documented in `docs/OLLAMA.md`.

## Revenue
Affiliate and digital-product income depends on audience trust, search/social distribution, conversion, and approved partner programmes. ₹1 lakh/month is an ambition, not a forecast or guarantee.
