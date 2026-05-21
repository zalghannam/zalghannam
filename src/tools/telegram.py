import httpx


def send(token: str, chat_id: str, text: str) -> None:
    httpx.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={"chat_id": chat_id, "text": text, "parse_mode": "Markdown"},
        timeout=30.0,
    )
