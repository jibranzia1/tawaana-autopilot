"""Upload Tawaana Reels to YouTube as Shorts, after they have gone out on Instagram.

    python scripts/youtube.py            # upload what is due (safe to run often)
    python scripts/youtube.py --dry-run  # show what would upload

Needs env YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (Google Cloud project
"Tawaana Autopilot", OAuth client "Tawaana GitHub uploader"). Without them it exits
quietly, so the publish workflow keeps working before YouTube is set up.

What uploads (config/youtube.json):
  * every Reel dated on/after "start_date" once Instagram has posted it
  * "backfill": older Reels, each on its own date
Each upload is logged as log/published.json[<id>]["youtube"], so nothing uploads twice.
Never prints tokens.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime

import requests

sys.path.insert(0, os.path.dirname(__file__))
from publish import LOG, ROOT, TZ, load_queue, say  # noqa: E402

CFG = json.loads((ROOT / "config" / "youtube.json").read_text())
TOKEN_URL = "https://oauth2.googleapis.com/token"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"


def access_token() -> str:
    r = requests.post(TOKEN_URL, data={
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }, timeout=60)
    if r.status_code != 200:
        sys.exit(f"youtube: could not refresh the sign-in ({r.status_code}: {r.json().get('error', '?')}). "
                 "Make a new refresh token and update the YT_REFRESH_TOKEN secret.")
    return r.json()["access_token"]


def clean(text: str) -> str:
    return text.replace("<", "").replace(">", "")


def metadata(p: dict) -> dict:
    base = re.sub(r"\s+", " ", p.get("title") or p["id"][11:].replace("-", " ").title()).strip()
    title = clean(f"{base} | Tawaana #Shorts")[:100]
    tags_from_caption = [h.lstrip("#") for h in p.get("hashtags", [])]
    desc = clean(p.get("caption", ""))
    desc += "\n\nShop: https://tawaana.com\nInstagram: https://www.instagram.com/tawaanapk\nTikTok: https://www.tiktok.com/@tawaanapk\n"
    desc += "\n" + " ".join(f"#{t}" for t in (tags_from_caption + ["Shorts"])[:8])
    tags = list(dict.fromkeys(tags_from_caption + CFG.get("tags", [])))[:15]
    return {
        "snippet": {"title": title, "description": desc[:4900], "tags": tags,
                    "categoryId": CFG.get("category_id", "26"), "defaultLanguage": "en"},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": True},
    }


def upload(p: dict, token: str) -> dict:
    with tempfile.NamedTemporaryFile(suffix=".mp4") as f:
        r = requests.get(p["media"][0], timeout=300)
        r.raise_for_status()
        f.write(r.content)
        f.flush()
        size = os.path.getsize(f.name)
        init = requests.post(UPLOAD_URL, json=metadata(p), timeout=60, headers={
            "Authorization": f"Bearer {token}", "X-Upload-Content-Type": "video/mp4",
            "X-Upload-Content-Length": str(size)})
        if init.status_code != 200:
            raise RuntimeError(f"start upload {init.status_code}: {init.text[:300]}")
        with open(f.name, "rb") as fh:
            put = requests.put(init.headers["Location"], data=fh, timeout=900, headers={
                "Authorization": f"Bearer {token}", "Content-Type": "video/mp4"})
        if put.status_code not in (200, 201):
            raise RuntimeError(f"upload {put.status_code}: {put.text[:300]}")
        vid = put.json()["id"]
        status = put.json().get("status", {}).get("privacyStatus")
        return {"id": vid, "url": f"https://youtube.com/shorts/{vid}", "privacy": status}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not all(os.environ.get(k) for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        say("youtube: secrets not set yet, skipping")
        return
    now = datetime.now(TZ)
    today, hhmm = now.strftime("%Y-%m-%d"), now.strftime("%H:%M")
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    reels = {p["id"]: p for p in load_queue("posts") if p["type"] == "reel"}
    backfill = {b["id"]: b["date"] for b in CFG.get("backfill", [])}
    due = []
    for pid, p in reels.items():
        rec = log.get(pid, {})
        if rec.get("youtube"):
            continue
        if pid in backfill:
            if backfill[pid] <= today and hhmm >= CFG.get("backfill_time", "19:45"):
                due.append(p)
        elif p["date"] >= CFG["start_date"] and rec.get("instagram"):
            due.append(p)
    if not due:
        say("youtube: nothing to upload")
        return
    token = None if a.dry_run else access_token()
    failures = []
    for p in due[: CFG.get("max_per_run", 2)]:
        meta = metadata(p)
        say(f"youtube: {p['id']} -> {meta['snippet']['title']}")
        if a.dry_run:
            continue
        try:
            res = upload(p, token)
            res["at"] = datetime.now(TZ).isoformat(timespec="seconds")
            log.setdefault(p["id"], {})["youtube"] = res
            say(f"  youtube: posted {res['url']} ({res['privacy']})")
            if res["privacy"] != "public":
                failures.append(f"{p['id']}/youtube: uploaded but YouTube set it to {res['privacy']}")
        except Exception as e:  # noqa: BLE001
            failures.append(f"{p['id']}/youtube: {e}")
            say(f"  youtube: FAILED {e}")
        LOG.write_text(json.dumps(log, indent=2) + "\n")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
