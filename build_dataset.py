#!/usr/bin/env python3
"""Build the AI Tools and Free Deals Dataset from the public source-site APIs.

Sources (public JSON, programmatic use explicitly allowed by the sites):
  - tools: https://aitujian.cn/api/tools
  - deals: https://aispoils.com/api/deals
  - news:  https://aitujian.cn/api/news

Only whitelisted public fields are kept; internal maintenance fields
(visits, url_src, *_hash, name_en_src, page_url, ...) are stripped.
Deals marked 待核实 (unverified) on the source site are excluded so the
published dataset only contains entries the source has checked.

Run by .github/workflows/sync-dataset.yml once a day; can also be run
locally with nothing but the Python 3 standard library:

    python3 build_dataset.py
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "dataset"

SOURCES = {
    # dataset -> (api url, items key in the response, source page)
    "tools": ("https://aitujian.cn/api/tools", "tools", "https://aitujian.cn/"),
    "deals": ("https://aispoils.com/api/deals", "items", "https://aispoils.com/"),
    "news": ("https://aitujian.cn/api/news", "items", "https://aitujian.cn/news.html"),
}

# Public fields kept per dataset (whitelist).
KEEP = {
    "tools": ["name", "name_en", "category", "desc", "desc_en", "tags",
              "url", "pricing", "region", "slug", "heat"],
    "deals": ["id", "name", "type", "title", "title_en", "detail", "detail_en",
              "url", "valid", "source", "added", "timeliness"],
    "news": ["title", "title_en", "tag", "url", "desc", "slug", "date"],
}

META = {
    "publisher": "AI Tools and Free Deals Dataset",
    "website": "https://aitujian.cn/",
    "sister_sites": [
        {"name": "AI tools directory", "url": "https://aitujian.cn/"},
        {"name": "Curated AI toolbox", "url": "https://aigembox.com/"},
        {"name": "Free AI quotas and deals", "url": "https://aispoils.com/"},
        {"name": "Free AI tools collection", "url": "https://aifreehubs.com/"},
    ],
    "license": "CC BY 4.0",
    "note": "公开目录数据，源站每小时更新，本仓库每日自动同步。字段已脱敏，不含浏览统计与内部来源字段。",
}


def fetch_json(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "ai-tools-and-free-deals-dataset sync (+https://github.com/viki476996451/ai-tools-and-free-deals-dataset)"}
    )
    last_err = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as err:  # noqa: BLE001 - retry any fetch failure
            last_err = err
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"failed to fetch {url}: {last_err}")


def build(key):
    url, items_key, source_page = SOURCES[key]
    raw = fetch_json(url)
    items = raw.get(items_key, []) if isinstance(raw, dict) else raw
    keep = KEEP[key]
    clean = []
    for it in items:
        if not isinstance(it, dict):
            continue
        if key == "deals" and it.get("valid") == "待核实":
            continue  # unverified on the source site; not published here
        row = {k: it[k] for k in keep if k in it and it[k] not in (None, "")}
        if row:
            clean.append(row)
    if not clean:
        raise RuntimeError(f"{key}: source returned no usable items, refusing to overwrite")
    meta = dict(META)
    meta["dataset"] = key
    meta["count"] = len(clean)
    meta["source_page"] = source_page
    meta["source_api"] = url
    if isinstance(raw, dict) and raw.get("updated"):
        meta["source_updated"] = raw["updated"]
    dest = OUT / f"{key}.json"
    with open(dest, "w", encoding="utf-8") as f:
        json.dump({"_meta": meta, "items": clean}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{key}: {len(clean)} items -> dataset/{dest.name} ({dest.stat().st_size} B)")
    return len(clean)


def main():
    OUT.mkdir(exist_ok=True)
    counts = {key: build(key) for key in SOURCES}
    print("counts:", json.dumps(counts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
