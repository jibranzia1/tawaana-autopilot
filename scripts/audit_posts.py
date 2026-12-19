"""Read-only audit: list every Instagram post and Facebook Page post, with a small thumbnail.

    python scripts/audit_posts.py

Writes audit/posts.json and audit/thumbs/<platform>_<id>.jpg. Changes nothing on Meta.
"""
from __future__ import annotations

import io
import json
import os
import sys

import requests
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from publish import GRAPH, META, ROOT, call, say  # noqa: E402

OUT = ROOT / "audit"
THUMBS = OUT / "thumbs"


def pages(endpoint, token, **params):
    url, first = endpoint, True
    while url:
        body = call("GET", url, token, **params) if first else requests.get(url, timeout=120).json()
        first = False
        yield from body.get("data", [])
        url = body.get("paging", {}).get("next")


def thumb(src, name):
    if not src:
        return None
    try:
        r = requests.get(src, timeout=60)
        r.raise_for_status()
        im = Image.open(io.BytesIO(r.content)).convert("RGB")
        im.thumbnail((360, 360))
        im.save(THUMBS / f"{name}.jpg", quality=80)
        return f"{name}.jpg"
    except Exception as e:  # noqa: BLE001
        say(f"thumb failed for {name}: {e.__class__.__name__}")
        return None


def main():
    token = os.environ["META_PAGE_TOKEN"]
    page = os.environ.get("FB_PAGE_ID") or META.get("facebook_page_id")
    ig = os.environ.get("IG_USER_ID") or META.get("instagram_user_id")
    page_token = call("GET", f"{GRAPH}/{page}", token, fields="access_token").get("access_token") or token
    if not ig:
        ig = call("GET", f"{GRAPH}/{page}", token, fields="instagram_business_account{id}")["instagram_business_account"]["id"]
    THUMBS.mkdir(parents=True, exist_ok=True)
    out = {"instagram": [], "facebook": []}

    for m in pages(f"{GRAPH}/{ig}/media", token, limit=100,
                   fields="id,caption,media_type,media_product_type,permalink,timestamp,media_url,"
                          "thumbnail_url,children{media_type,media_url,thumbnail_url}"):
        src = m.get("thumbnail_url") or m.get("media_url")
        kids = m.get("children", {}).get("data", [])
        if m.get("media_type") == "CAROUSEL_ALBUM" and kids:
            src = kids[0].get("thumbnail_url") or kids[0].get("media_url")
        out["instagram"].append({
            "id": m["id"], "time": m.get("timestamp"), "type": m.get("media_product_type") or m.get("media_type"),
            "media_type": m.get("media_type"), "slides": len(kids) or None,
            "permalink": m.get("permalink"), "caption": (m.get("caption") or "")[:400],
            "thumb": thumb(src, f"ig_{m['id']}"),
        })
    say(f"instagram: {len(out['instagram'])} posts")

    for p in pages(f"{GRAPH}/{page}/published_posts", page_token, limit=100,
                   fields="id,message,created_time,permalink_url,full_picture,status_type"):
        out["facebook"].append({
            "id": p["id"], "time": p.get("created_time"), "type": p.get("status_type"),
            "permalink": p.get("permalink_url"), "caption": (p.get("message") or "")[:400],
            "thumb": thumb(p.get("full_picture"), f"fb_{p['id']}"),
        })
    say(f"facebook: {len(out['facebook'])} posts")
    (OUT / "posts.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
