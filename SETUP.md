# Setup Checklist

Add each value below as a **GitHub Actions secret** (Repo → Settings → Secrets and variables → Actions → New repository secret). The agent reads them as environment variables. Anything you skip = that job logs a notice and is skipped on the next run, the others keep working.

## Tier 1 — Bare minimum to run anything

| Secret name | Where to get it | Used for |
| --- | --- | --- |
| `ANTHROPIC_API_KEY` | https://console.anthropic.com → API Keys | The agent's brain (writing captions, picking actions, generating SEO copy) |
| `SALLA_ACCESS_TOKEN` | https://salla.dev → My Apps → create a Private App → copy the access token | Reading products, orders, abandoned carts; publishing pages |
| `SALLA_STORE_ID` | Your Salla dashboard URL (numeric ID) | Scoping API calls |

Once these three are in, the agent will run **read-only** every 15 min and log what it *would* do.

## Tier 2 — Cart recovery

Pick ONE channel (WhatsApp recommended for KSA):

### WhatsApp Cloud API (Meta, free up to 1000 conversations/month)
| Secret | Source |
| --- | --- |
| `WHATSAPP_TOKEN` | https://developers.facebook.com → your app → WhatsApp → Permanent token |
| `WHATSAPP_PHONE_ID` | Same page, "Phone number ID" |

### OR Email (SMTP fallback)
| Secret | Source |
| --- | --- |
| `SMTP_HOST` | e.g. `smtp.gmail.com` |
| `SMTP_USER` | Your sending email |
| `SMTP_PASS` | App password (Gmail: https://myaccount.google.com/apppasswords) |

## Tier 3 — Auto-poster to social

These all require approved business accounts. Skip any you don't have yet — agent will post to whatever's configured.

| Secret | Source |
| --- | --- |
| `TIKTOK_ACCESS_TOKEN` | https://developers.tiktok.com → Content Posting API |
| `INSTAGRAM_ACCESS_TOKEN` | Meta Graph API → Instagram Graph API (needs FB Business + IG Business account) |
| `INSTAGRAM_BUSINESS_ID` | From `/me/accounts` graph call |
| `SNAPCHAT_ACCESS_TOKEN` | https://kit.snapchat.com → Creative Kit / Marketing API |

## Tier 4 — SEO content

| Secret | Source |
| --- | --- |
| `GSC_SERVICE_ACCOUNT_JSON` | https://console.cloud.google.com → IAM → Service Accounts → create key (JSON). Then add the service-account email as a user in Search Console. Paste the entire JSON as one secret. |
| `GSC_SITE_URL` | e.g. `sc-domain:dreamyhush.com` |

## Tier 5 — Notifications (optional but recommended)

| Secret | Source |
| --- | --- |
| `TELEGRAM_BOT_TOKEN` | https://t.me/botfather → `/newbot` |
| `TELEGRAM_CHAT_ID` | Send any message to your bot, then visit `https://api.telegram.org/bot<TOKEN>/getUpdates` |

The agent will DM you a daily summary: carts recovered, posts published, SEO pages added.

---

## Order I recommend gathering these

1. **`ANTHROPIC_API_KEY`** (5 min, $5 credit gets you started)
2. **`SALLA_ACCESS_TOKEN`** (10 min)
3. **`TELEGRAM_BOT_TOKEN`** so you can see what the agent's doing (5 min)
4. Then WhatsApp OR SMTP (whatever's faster — SMTP/Gmail app password takes 2 min, WhatsApp takes a day for Meta review)
5. Social tokens last (each platform takes 1–7 days for app approval)

Tell me when Tier 1 + Telegram are done and I'll help you do a first dry run.
