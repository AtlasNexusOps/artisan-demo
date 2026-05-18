#!/usr/bin/env python3
"""Publie un article Dev.to via l'API"""
import json, sys, urllib.request

API_KEY = "tQxUP22D9YGedhrvz5hPUn6R"
API_URL = "https://dev.to/api/articles"

def publish_article(markdown_path, publish=False):
    with open(markdown_path) as f:
        body = f.read()

    # Extraire titre et description du markdown
    lines = body.strip().split("\n")
    title = lines[0].replace("## ", "").strip() if lines[0].startswith("##") else "Article AtlasNexus"
    desc = lines[2].strip() if len(lines) > 2 else "Demonstration de refonte web artisan."

    article = {
        "article": {
            "title": title,
            "description": desc,
            "body_markdown": body,
            "tags": ["webdev", "artisan", "refonte", "tailwindcss", "pwa"],
            "series": "Refontes artisans",
            "published": publish,
        }
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(article).encode(),
        headers={
            "Content-Type": "application/json",
            "api-key": API_KEY,
            "User-Agent": "AtlasNexusOps",
        },
        method="POST",
    )

    try:
        resp = urllib.request.urlopen(req)
        data = json.loads(resp.read())
        print(f"[OK] Article cree (draft): https://dev.to/{data['slug']}")
        print(f"     URL: {data['url']}")
        return data
    except urllib.error.HTTPError as e:
        print(f"[ERREUR] {e.code}: {e.read().decode()[:300]}")
        return None

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else None
    if not path:
        print("Usage: python3 publie-devto.py article-devto.md")
        sys.exit(1)
    publish_article(path)
