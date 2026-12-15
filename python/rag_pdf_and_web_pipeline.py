"""Unified PDF + Website Documentation RAG Chunk Pipeline using KStack Lab Apify Actors."""

from __future__ import annotations

import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN environment variable first.")

    client = ApifyClient(token)

    # 1. Extract PDF -> Markdown, tables & RAG chunks
    pdf_run = client.actor("kstack-lab/pdf-to-markdown-rag").call(
        run_input={
            "pdfUrls": ["https://arxiv.org/pdf/1706.03762.pdf"],
            "extractTables": True,
            "includeRagChunks": True,
            "chunkSizeTokens": 512,
            "chunkOverlapTokens": 64,
            "maxPagesPerPdf": 10,
        }
    )
    pdf_items = client.dataset(pdf_run["defaultDatasetId"]).list_items().items

    # 2. Crawl documentation website -> clean Markdown, RAG chunks & llms.txt
    web_run = client.actor("kstack-lab/website-to-markdown-rag").call(
        run_input={
            "urls": ["https://docs.python.org/3/tutorial/index.html"],
            "crawlSameOrigin": True,
            "restrictToPathPrefix": True,
            "maxPages": 10,
            "stripBoilerplate": True,
            "includeRagChunks": True,
            "chunkSizeTokens": 512,
        }
    )
    web_items = client.dataset(web_run["defaultDatasetId"]).list_items().items
    llms_txt_rec = client.key_value_store(web_run["defaultKeyValueStoreId"]).get_record("LLMS_TXT")

    all_chunks = []
    for doc in pdf_items:
        if doc.get("status") == "ok":
            all_chunks.extend(doc.get("chunks", []))
    for page in web_items:
        if page.get("status") == "ok":
            all_chunks.extend(page.get("chunks", []))

    print(f"Collected {len(all_chunks)} RAG chunks ready for embedding/upsert.")
    if llms_txt_rec:
        print("\nGenerated llms.txt preview:\n", str(llms_txt_rec.get("value", ""))[:400])


if __name__ == "__main__":
    main()
