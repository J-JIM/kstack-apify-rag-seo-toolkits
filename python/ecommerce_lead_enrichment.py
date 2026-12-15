"""Global & Korean D2C E-Commerce Stack + GTM Deep Scan Enrichment."""

from __future__ import annotations

import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN environment variable first.")

    client = ApifyClient(token)
    run = client.actor("kstack-lab/ecommerce-stack-detector").call(
        run_input={
            "urls": ["https://allbirds.com", "https://kahi.co.kr", "https://andblank.com"],
            "deepScan": True,
            "maxConcurrency": 8,
        }
    )
    items = client.dataset(run["defaultDatasetId"]).list_items().items
    for row in items:
        print(
            f"{row.get('domain')} | platform={row.get('platform')} | "
            f"pg={row.get('payment_gateways')} | pixels={row.get('pixels')} | "
            f"missing_pixels={row.get('not_detected_pixels')}"
        )


if __name__ == "__main__":
    main()
