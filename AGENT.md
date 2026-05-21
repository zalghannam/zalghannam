# DreamyHush Autonomous Agent

An AI agent that runs your Salla store on autopilot. Hosted on GitHub Actions (free, zero servers). Claude is the brain; the agent decides each run what's worth doing.

## What it does

1. **Cart recovery** — watches Salla for abandoned carts, messages the customer via WhatsApp (or email fallback) with a personalized nudge.
2. **Auto-poster** — generates captions for new products and posts to TikTok / Instagram / Snapchat.
3. **SEO content** — pulls underperforming queries from Google Search Console and writes Arabic + English content, publishes to Salla.

## Architecture

```
GitHub Actions cron ──► src/agent.py
                          │
                          ├─ tools/salla.py
                          ├─ tools/whatsapp.py
                          ├─ tools/social.py
                          ├─ tools/search_console.py
                          └─ tools/llm.py  (Claude)
                          │
                       state/*.json (committed back)
```

State is committed back to the repo after each run, so the agent remembers what it already did — no database to maintain.

## Setup

See [SETUP.md](./SETUP.md) for the credential checklist.
