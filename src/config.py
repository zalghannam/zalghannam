import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    anthropic_api_key: str | None
    salla_access_token: str | None
    salla_store_id: str | None
    whatsapp_token: str | None
    whatsapp_phone_id: str | None
    smtp_host: str | None
    smtp_user: str | None
    smtp_pass: str | None
    tiktok_access_token: str | None
    instagram_access_token: str | None
    instagram_business_id: str | None
    snapchat_access_token: str | None
    gsc_service_account_json: str | None
    gsc_site_url: str | None
    telegram_bot_token: str | None
    telegram_chat_id: str | None

    @classmethod
    def from_env(cls) -> "Config":
        get = os.environ.get
        return cls(
            anthropic_api_key=get("ANTHROPIC_API_KEY"),
            salla_access_token=get("SALLA_ACCESS_TOKEN"),
            salla_store_id=get("SALLA_STORE_ID"),
            whatsapp_token=get("WHATSAPP_TOKEN"),
            whatsapp_phone_id=get("WHATSAPP_PHONE_ID"),
            smtp_host=get("SMTP_HOST"),
            smtp_user=get("SMTP_USER"),
            smtp_pass=get("SMTP_PASS"),
            tiktok_access_token=get("TIKTOK_ACCESS_TOKEN"),
            instagram_access_token=get("INSTAGRAM_ACCESS_TOKEN"),
            instagram_business_id=get("INSTAGRAM_BUSINESS_ID"),
            snapchat_access_token=get("SNAPCHAT_ACCESS_TOKEN"),
            gsc_service_account_json=get("GSC_SERVICE_ACCOUNT_JSON"),
            gsc_site_url=get("GSC_SITE_URL"),
            telegram_bot_token=get("TELEGRAM_BOT_TOKEN"),
            telegram_chat_id=get("TELEGRAM_CHAT_ID"),
        )

    def have_cart_recovery_channel(self) -> bool:
        return bool(self.whatsapp_token) or bool(self.smtp_host)

    def have_any_social(self) -> bool:
        return bool(self.tiktok_access_token or self.instagram_access_token or self.snapchat_access_token)
