import httpx

BASE = "https://api.salla.dev/admin/v2"


class SallaClient:
    def __init__(self, access_token: str) -> None:
        self._client = httpx.Client(
            base_url=BASE,
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=30.0,
        )

    def list_abandoned_carts(self, since_iso: str | None = None) -> list[dict]:
        params = {"per_page": 50}
        if since_iso:
            params["from_date"] = since_iso
        r = self._client.get("/carts/abandoned", params=params)
        r.raise_for_status()
        return r.json().get("data", [])

    def list_products(self, page: int = 1) -> list[dict]:
        r = self._client.get("/products", params={"page": page, "per_page": 50})
        r.raise_for_status()
        return r.json().get("data", [])

    def get_product(self, product_id: int | str) -> dict:
        r = self._client.get(f"/products/{product_id}")
        r.raise_for_status()
        return r.json().get("data", {})

    def create_page(self, title: str, content_html: str, slug: str) -> dict:
        r = self._client.post("/pages", json={"title": title, "content": content_html, "slug": slug, "status": "published"})
        r.raise_for_status()
        return r.json().get("data", {})

    def close(self) -> None:
        self._client.close()
