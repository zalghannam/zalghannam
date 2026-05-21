import sys
import traceback
from datetime import datetime, timezone

from src.config import Config
from src.jobs import auto_post, cart_recovery, seo_content
from src.tools import telegram
from src.tools.salla import SallaClient


def main() -> int:
    cfg = Config.from_env()
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    report: list[str] = [f"*DreamyHush agent run* — {started}"]

    if not cfg.anthropic_api_key:
        report.append("❌ ANTHROPIC_API_KEY missing — cannot run.")
        _notify(cfg, "\n".join(report))
        return 1
    if not cfg.salla_access_token:
        report.append("❌ SALLA_ACCESS_TOKEN missing — cannot run.")
        _notify(cfg, "\n".join(report))
        return 1

    salla = SallaClient(cfg.salla_access_token)
    try:
        for label, job in (
            ("cart_recovery", cart_recovery.run),
            ("auto_post", auto_post.run),
            ("seo_content", seo_content.run),
        ):
            try:
                result = job(cfg, salla)
                report.append(f"• {label}: {result.get('status')} ({result.get('processed', result.get('reason', ''))})")
            except Exception:
                report.append(f"• {label}: crashed\n```\n{traceback.format_exc()[-500:]}\n```")
    finally:
        salla.close()

    _notify(cfg, "\n".join(report))
    return 0


def _notify(cfg: Config, text: str) -> None:
    print(text)
    if cfg.telegram_bot_token and cfg.telegram_chat_id:
        try:
            telegram.send(cfg.telegram_bot_token, cfg.telegram_chat_id, text)
        except Exception as exc:
            print(f"telegram notify failed: {exc}")


if __name__ == "__main__":
    sys.exit(main())
