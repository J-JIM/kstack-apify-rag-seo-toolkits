# KStack Lab — Lightweight RAG, SEO/GEO & E-Commerce Toolkits (n8n · MCP · Python)

Ready-to-import **n8n workflows**, **Model Context Protocol (MCP)** configurations, and **Python** scripts powered by [KStack Lab's](https://apify.com/kstack-lab) pure-HTTP, 512 MB Apify Actors.

All four Actors are engineered for **speed, predictable Pay-Per-Event pricing, zero headless browser overhead, strict SSRF protection, and $0 billing on WAF challenges, HTTP errors, timeouts, or blocked targets**.

---

## Included Toolkits & Apify Actors

| # | Use Case | Apify Actor | Pricing (`$0` on Errors/WAF) | Templates Included |
|---|---|---|---|---|
| 1 | **PDF to Markdown, Tables & RAG Chunks** | [`kstack-lab/pdf-to-markdown-rag`](https://apify.com/kstack-lab/pdf-to-markdown-rag) | `$0.005/PDF` + `$0.001/page` | [n8n](n8n/03_pdf_to_markdown_rag.json) · [Python](python/rag_pdf_and_web_pipeline.py) |
| 2 | **Website to Markdown, RAG Chunks & `llms.txt`** | [`kstack-lab/website-to-markdown-rag`](https://apify.com/kstack-lab/website-to-markdown-rag) | `$0.002/page` (`$2/1K`) | [n8n](n8n/04_website_to_markdown_llms_txt.json) · [Python](python/rag_pdf_and_web_pipeline.py) |
| 3 | **SEO, GEO & 18-Bot AI Crawler Readiness Audit** | [`kstack-lab/ai-readiness-seo-audit`](https://apify.com/kstack-lab/ai-readiness-seo-audit) | `$0.01/site` (`$10/1K`) | [n8n](n8n/02_ai_readiness_seo_geo_audit.json) · [Python](python/seo_geo_batch_audit.py) |
| 4 | **E-Commerce Tech Stack, PG & Pixel Detector (Global & KR)** | [`kstack-lab/ecommerce-stack-detector`](https://apify.com/kstack-lab/ecommerce-stack-detector) | `$0.003/site` (`$3/1K`) | [n8n](n8n/01_ecommerce_stack_detector.json) · [Python](python/ecommerce_lead_enrichment.py) |

---

## 1. Quickstart: Claude Desktop / Cursor (MCP)

Copy [mcp/claude_desktop_and_cursor_mcp.json](mcp/claude_desktop_and_cursor_mcp.json) into your MCP client config and replace `YOUR_APIFY_TOKEN` with your Apify personal API token:

```json
{
  "mcpServers": {
    "kstack-lab-apify": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "kstack-lab/pdf-to-markdown-rag,kstack-lab/website-to-markdown-rag,kstack-lab/ai-readiness-seo-audit,kstack-lab/ecommerce-stack-detector"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Once connected, your AI agent can directly:
- Convert any public PDF URL or private base64 PDF into Markdown, JSON/Markdown tables, and overlapping RAG chunks.
- Crawl documentation pages into clean Markdown (nav/cookie chrome stripped) plus a compiled `llms.txt` index.
- Audit any domain for SEO + GEO/AEO + RFC 9309 AI crawler access (`GPTBot`, `ClaudeBot`, `PerplexityBot`, etc.) + SPA empty-shell detection.
- Detect global & Korean D2C stacks (Shopify, WooCommerce, Cafe24, Imweb, Godomall, Toss/KCP/Inicis/Stripe, GTM deep scan, Meta/GA4/Naver/Kakao pixels).

---

## 2. Quickstart: n8n Workflows

1. Open n8n and choose **Import from File**.
2. Select any JSON workflow in [`n8n/`](n8n/).
3. Configure Query Auth credential with `token = YOUR_APIFY_TOKEN` on the HTTP Request node.
4. Connect the downstream output directly to Pinecone, Qdrant, Supabase Vector Store, Google Sheets, Notion, or Slack.

---

## 3. Quickstart: Python (`apify-client`)

```bash
pip install apify-client
export APIFY_TOKEN="apify_api_..."

# Unified PDF + Documentation Website RAG chunk ingestion
python3 python/rag_pdf_and_web_pipeline.py

# Batch SEO + GEO + AI crawler readiness audit & auto-generated llms.txt export
python3 python/seo_geo_batch_audit.py

# Global & Korean D2C e-commerce stack + GTM deep scan enrichment
python3 python/ecommerce_lead_enrichment.py
```

---

## Engineering Design Principles

- **512 MB Pure-HTTP Runtime:** No Chromium/Playwright overhead — sub-second to few-second cold starts and ultra-low platform usage.
- **MIT / BSD Clean Stack:** PDF extraction uses `pdfplumber` + `pypdf` (no AGPL `PyMuPDF`); e-commerce signatures are 100% original (no GPL Wappalyzer datasets).
- **CJK & Korean Native Support:** Automatic `UTF-8` / `EUC-KR` / `CP949` decoding and CJK-aware token estimation for RAG chunking.
- **Zero-Charge Failure Policy:** SSRF private/loopback hosts, Cloudflare/WAF challenges, HTTP 4xx/5xx responses, timeouts, and invalid/encrypted files are reported clearly in the dataset with **$0.00 charged**.

---

## License

MIT License — templates and example scripts in this repository are free to use and modify.
