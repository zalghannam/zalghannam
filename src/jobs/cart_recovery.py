from src import state
from src.config import Config
from src.tools import email as email_tool
from src.tools import llm, whatsapp
from src.tools.salla import SallaClient


def run(cfg: Config, salla: SallaClient) -> dict:
    if not cfg.have_cart_recovery_channel():
        return {"status": "skipped", "reason": "no channel configured (WhatsApp or SMTP)"}

    sent = state.load("carts_sent")
    carts = salla.list_abandoned_carts()
    actions: list[str] = []

    for cart in carts:
        cart_id = str(cart.get("id"))
        if cart_id in sent:
            continue
        customer = cart.get("customer") or {}
        name = customer.get("first_name") or "صديقنا"
        phone = customer.get("mobile")
        mail = customer.get("email")
        items = ", ".join(i.get("name", "") for i in cart.get("items", []))
        total = cart.get("total", {}).get("amount")

        prompt = (
            f"Write a short, warm Arabic WhatsApp message (max 2 sentences, no emojis spam) to {name} "
            f"who abandoned a cart with: {items} (total {total} SAR). Gentle nudge, no discount unless cart > 200 SAR."
        )
        message = llm.chat(
            cfg.anthropic_api_key,
            system="You are a friendly Saudi e-commerce assistant for DreamyHush store.",
            user=prompt,
            max_tokens=200,
        )

        try:
            if cfg.whatsapp_token and phone:
                whatsapp.send_text(cfg.whatsapp_token, cfg.whatsapp_phone_id, phone, message)
                actions.append(f"whatsapp:{cart_id}")
            elif cfg.smtp_host and mail:
                email_tool.send(cfg.smtp_host, cfg.smtp_user, cfg.smtp_pass, mail, "نسيت شي في السلة؟", message)
                actions.append(f"email:{cart_id}")
            else:
                continue
            sent[cart_id] = {"channel": actions[-1].split(":")[0]}
        except Exception as exc:
            actions.append(f"error:{cart_id}:{exc}")

    state.save("carts_sent", sent)
    return {"status": "ok", "processed": len(actions), "actions": actions}
