"""Batch SEO, GEO & AI Crawler Readiness Audit using kstack-lab/ai-readiness-seo-audit."""

from __future__ import annotations

import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN environment variable first.")

    client = ApifyClient(token)
    run = client.actor("kstack-lab/ai-readiness-seo-audit").call(
        run_input={
            "urls": ["https://docs.python.org/3/", "https://apify.com"],
            "includeGeneratedFixes": True,
            "maxExtraPagesPerSite": 0,
        }
    )
    items = client.dataset(run["defaultDatasetId"]).list_items().items
    for row in items:
        print(
            f"{row.get('domain')} | status={row.get('status')} | "
            f"SEO={row.get('seo_score')} | AI_Ready={row.get('ai_readiness_score')} | "
            f"llms_txt={row.get('llms_txt_found')} | spa_shell={row.get('is_spa_empty_shell')}"
        )


if __name__ == "__main__":
    main()
