from anthropic import Anthropic

MODEL = "claude-sonnet-4-6"


def chat(api_key: str, system: str, user: str, max_tokens: int = 1024) -> str:
    client = Anthropic(api_key=api_key)
    resp = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return "".join(block.text for block in resp.content if block.type == "text")
