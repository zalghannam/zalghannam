import httpx


def send_text(token: str, phone_id: str, to: str, body: str) -> dict:
    url = f"https://graph.facebook.com/v21.0/{phone_id}/messages"
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": body},
    }
    r = httpx.post(url, headers={"Authorization": f"Bearer {token}"}, json=payload, timeout=30.0)
    r.raise_for_status()
    return r.json()
