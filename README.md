# E-Commerce, SEO, Google Maps & AI RAG Scrapers (Python CLI Toolkit)

One lightweight Python CLI connecting 6 high-utility DataFusionX Apify Actors for **Amazon product/review scraping**, **Google Maps leads**, **Google Autocomplete SEO/AEO keywords**, **semantic website crawling**, and **Microsoft MarkItDown PDF/DOCX-to-Markdown conversion**:

* **[Amazon All-in-One Product Scraper](https://apify.com/devil_port369-owner/amazon-scraper)** (`5.0★` · `From $2.50/1K`)
* **[Amazon Global Market Intelligence Scout](https://apify.com/devil_port369-owner/amazon)** (`5.0★`)
* **[Google Maps Scraper](https://apify.com/devil_port369-owner/google-maps-scraper)** (`From $1.20/1K`)
* **[Website Contact, Email, Ad-Pixel & Tech Stack Enricher](https://apify.com/devil_port369-owner/website-contact-tech-enricher)** — Enrich Google Maps/Yelp/Thumbtack datasets with emails, MX providers, Meta/Google pixels, CRM tools & missing live-chat audits

## Ready-to-Import n8n Workflow (Google Maps → Emails, Ad Pixels & Tech Audit)

Import [`n8n_website_enricher_workflow.json`](./n8n_website_enricher_workflow.json) into n8n (**Workflows → Import from File**) to enrich any Google Maps, Yelp, or Thumbtack Apify dataset with verified emails, MX providers, ad pixels, and missing live-chat/booking audits straight into Google Sheets.
* **[SEO Keywords Finder (Google Autocomplete)](https://apify.com/devil_port369-owner/seo-keywords-finder)** (`From $2.00/1K`)
* **[Web Crawler & Semantic Schema Extractor](https://apify.com/devil_port369-owner/web-crawler)** (`5.0★ · 8 reviews`)
* **[Microsoft MarkItDown File to Markdown API](https://apify.com/devil_port369-owner/microsoft-markItDown-converter)** (`From $0.01/file`)

---

## Quickstart

```bash
pip install -r requirements.txt
export APIFY_TOKEN="your_apify_api_token"

python toolkit.py amazon --queries "wireless headphones" --geocode us --out amazon.csv
python toolkit.py maps --queries "coffee shop" --location "New York, USA" --max-places 30 --out maps_leads.csv
python toolkit.py seo-keywords --seeds "email verifier" "cold outreach" --out keywords.csv
python toolkit.py crawl --urls https://apify.com --max-depth 1 --out pages.json
python toolkit.py markitdown --urls https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf --out docs.json
```

MIT License.
