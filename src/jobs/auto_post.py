from src import state
from src.config import Config
from src.tools import llm, social
from src.tools.salla import SallaClient


def run(cfg: Config, salla: SallaClient) -> dict:
    if not cfg.have_any_social():
        return {"status": "skipped", "reason": "no social tokens configured"}

    posted = state.load("products_posted")
    products = salla.list_products()
    actions: list[str] = []

    for product in products:
        pid = str(product.get("id"))
        if pid in posted:
            continue
        name = product.get("name", "")
        desc = product.get("description", "")
        images = product.get("images") or []
        if not images:
            continue
        image_url = images[0].get("url")

        caption = llm.chat(
            cfg.anthropic_api_key,
            system="You write punchy Arabic+English captions for DreamyHush, a Saudi lifestyle store. 3 hashtags max.",
            user=f"Product: {name}\nDescription: {desc}\nWrite ONE caption suitable for TikTok/Instagram/Snap.",
            max_tokens=300,
        )

        record: dict = {}
        try:
            if cfg.instagram_access_token and cfg.instagram_business_id:
                social.post_instagram_image(cfg.instagram_access_token, cfg.instagram_business_id, image_url, caption)
                record["instagram"] = True
                actions.append(f"ig:{pid}")
        except Exception as exc:
            actions.append(f"ig-error:{pid}:{exc}")
        try:
            if cfg.snapchat_access_token:
                social.post_snapchat_story(cfg.snapchat_access_token, image_url, caption)
                record["snapchat"] = True
                actions.append(f"snap:{pid}")
        except Exception as exc:
            actions.append(f"snap-error:{pid}:{exc}")

        if record:
            posted[pid] = record

    state.save("products_posted", posted)
    return {"status": "ok", "processed": len(actions), "actions": actions}
