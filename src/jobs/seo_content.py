from src import state
from src.config import Config
from src.tools import llm
from src.tools.salla import SallaClient
from src.tools.search_console import top_queries


def run(cfg: Config, salla: SallaClient) -> dict:
    if not (cfg.gsc_service_account_json and cfg.gsc_site_url):
        return {"status": "skipped", "reason": "no Search Console credentials"}

    published = state.load("seo_pages")
    rows = top_queries(cfg.gsc_service_account_json, cfg.gsc_site_url, days=28, limit=200)

    opportunities = [
        r for r in rows
        if r.get("impressions", 0) >= 50
        and r.get("ctr", 0) < 0.02
        and r["keys"][0] not in published
    ]
    opportunities.sort(key=lambda r: -r.get("impressions", 0))
    target = opportunities[:1]

    actions: list[str] = []
    for row in target:
        keyword = row["keys"][0]
        article = llm.chat(
            cfg.anthropic_api_key,
            system="You write SEO-optimized Arabic content for DreamyHush. Output JSON with keys: title, slug, html (~600 words, h2 subheadings, internal links to /products).",
            user=f"Target keyword: {keyword}\nWrite the article.",
            max_tokens=2500,
        )
        try:
            import json
            data = json.loads(article)
            salla.create_page(data["title"], data["html"], data["slug"])
            published[keyword] = {"slug": data["slug"]}
            actions.append(f"published:{keyword}")
        except Exception as exc:
            actions.append(f"error:{keyword}:{exc}")

    state.save("seo_pages", published)
    return {"status": "ok", "processed": len(actions), "actions": actions}
