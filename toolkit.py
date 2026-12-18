#!/usr/bin/env python3
"""E-Commerce, SEO, Google Maps & RAG CLI powered by DataFusionX Apify Actors."""
import argparse, csv, json, os, sys
from apify_client import ApifyClient


def save_output(items, out_path):
    if out_path.lower().endswith(".json"):
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(items, f, indent=2)
    elif items:
        keys = sorted({k for r in items for k in r.keys()})
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            for r in items:
                w.writerow({k: json.dumps(v) if isinstance(v, (dict, list)) else v for k, v in r.items()})
    print(f"Saved {len(items)} items -> {out_path}")


def main() -> int:
    p = argparse.ArgumentParser(description="Amazon, Google Maps, SEO Keywords, Web Crawler & MarkItDown CLI.")
    sub = p.add_subparsers(dest="cmd", required=True)

    amz = sub.add_parser("amazon")
    amz.add_argument("--queries", nargs="+", required=True)
    amz.add_argument("--geocode", default="us")
    amz.add_argument("--max-pages", type=int, default=2)
    amz.add_argument("--out", default="amazon.csv")

    gm = sub.add_parser("maps")
    gm.add_argument("--queries", nargs="+", required=True)
    gm.add_argument("--location", required=True)
    gm.add_argument("--max-places", type=int, default=30)
    gm.add_argument("--out", default="maps_leads.csv")

    kw = sub.add_parser("seo-keywords")
    kw.add_argument("--seeds", nargs="+", required=True)
    kw.add_argument("--country", default="us")
    kw.add_argument("--out", default="seo_keywords.csv")

    cr = sub.add_parser("crawl")
    cr.add_argument("--urls", nargs="+", required=True)
    cr.add_argument("--max-depth", type=int, default=1)
    cr.add_argument("--out", default="crawled_pages.json")

    md = sub.add_parser("markitdown")
    md.add_argument("--urls", nargs="+", required=True)
    md.add_argument("--out", default="markdown_docs.json")

    args = p.parse_args()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN first.", file=sys.stderr)
        return 1

    client = ApifyClient(token)
    if args.cmd == "amazon":
        actor, inp = "devil_port369-owner/amazon-scraper", {"scraperType": "searchResults", "searchQueries": args.queries, "geocode": args.geocode, "maxPages": args.max_pages}
    elif args.cmd == "maps":
        actor, inp = "devil_port369-owner/google-maps-scraper", {"searchStrings": args.queries, "locationQuery": args.location, "maxPlaces": args.max_places, "includeContactEnrichment": True}
    elif args.cmd == "seo-keywords":
        actor, inp = "devil_port369-owner/seo-keywords-finder", {"keywords": args.seeds, "expandAlphabet": True, "country": args.country, "includeRelevance": True}
    elif args.cmd == "crawl":
        actor, inp = "devil_port369-owner/web-crawler", {"startUrls": args.urls, "maxDepth": args.max_depth}
    else:
        actor, inp = "devil_port369-owner/microsoft-markItDown-converter", {"fileUrls": args.urls, "cleanHtml": True}

    run = client.actor(actor).call(run_input=inp)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    save_output(items, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
