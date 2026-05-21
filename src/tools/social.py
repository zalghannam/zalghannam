import httpx


def post_tiktok_video(token: str, video_url: str, caption: str) -> dict:
    r = httpx.post(
        "https://open.tiktokapis.com/v2/post/publish/video/init/",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json={
            "post_info": {"title": caption, "privacy_level": "PUBLIC_TO_EVERYONE"},
            "source_info": {"source": "PULL_FROM_URL", "video_url": video_url},
        },
        timeout=30.0,
    )
    r.raise_for_status()
    return r.json()


def post_instagram_image(token: str, business_id: str, image_url: str, caption: str) -> dict:
    create = httpx.post(
        f"https://graph.facebook.com/v21.0/{business_id}/media",
        params={"image_url": image_url, "caption": caption, "access_token": token},
        timeout=30.0,
    )
    create.raise_for_status()
    creation_id = create.json()["id"]
    publish = httpx.post(
        f"https://graph.facebook.com/v21.0/{business_id}/media_publish",
        params={"creation_id": creation_id, "access_token": token},
        timeout=30.0,
    )
    publish.raise_for_status()
    return publish.json()


def post_snapchat_story(token: str, media_url: str, caption: str) -> dict:
    r = httpx.post(
        "https://kit.snapchat.com/v1/me/snaps",
        headers={"Authorization": f"Bearer {token}"},
        json={"media_url": media_url, "caption": caption},
        timeout=30.0,
    )
    r.raise_for_status()
    return r.json()
