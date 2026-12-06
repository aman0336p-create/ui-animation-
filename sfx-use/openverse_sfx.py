#!/usr/bin/env python3
"""Search and download SFX from Openverse (https://api.openverse.org/v1/).

No API key is needed for anonymous use (lower rate limit). If you
register an Openverse API key later, pass it as --api-key or set
OPENVERSE_API_KEY and it is sent as an Authorization header.

Usage:
  python3 openverse_sfx.py search "soft pop" --page-size 5
  python3 openverse_sfx.py search "whoosh" --license cc0,by --page-size 5
  python3 openverse_sfx.py download <audio-id> -o pop.wav
  python3 openverse_sfx.py fetch-slot pop -o ./sfx-library/pop/

Slots used by the sfx-use skill: pop, whoosh, click, sparkle, riser.
Always record the attribution + license for every file downloaded —
CC BY files must be credited, CC0 files need no credit.
Prefer license=cc0,by for commercial client work; avoid NC/ND unless
the client explicitly approves that restriction.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

BASE = "https://api.openverse.org/v1/audio/"

SLOTS = {
    "pop": "soft pop UI",
    "whoosh": "soft whoosh transition",
    "click": "mouse click UI",
    "sparkle": "sparkle twinkle",
    "riser": "riser swell impact",
}


def _req(url, api_key=None):
    headers = {"User-Agent": "SaaS-Editing-Skills/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    r = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(r, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def search(query, page_size=5, license_=None, api_key=None):
    params = {"q": query, "page_size": page_size}
    if license_:
        params["license"] = license_
    url = BASE + "?" + urllib.parse.urlencode(params)
    data = _req(url, api_key)
    out = []
    for r in data.get("results", []):
        out.append({
            "id": r["id"],
            "title": r.get("title"),
            "creator": r.get("creator"),
            "license": f"{r.get('license')} {r.get('license_version') or ''}".strip(),
            "license_url": r.get("license_url"),
            "duration_ms": r.get("duration"),
            "url": r.get("url"),  # preview mp3
            "detail_url": r.get("detail_url"),
            "attribution": r.get("attribution"),
            "provider": r.get("provider"),
        })
    return {"result_count": data.get("result_count"), "results": out}


def download(audio_id, out_path, api_key=None):
    data = _req(BASE + audio_id + "/", api_key)
    url = data.get("url")
    if not url:
        raise SystemExit(f"no preview url for {audio_id}")
    headers = {"User-Agent": "Muse-SFX/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp, open(out_path, "wb") as f:
        f.write(resp.read())
    meta = {
        "id": audio_id,
        "title": data.get("title"),
        "creator": data.get("creator"),
        "license": data.get("license"),
        "license_url": data.get("license_url"),
        "attribution": data.get("attribution"),
        "source_url": url,
        "detail_url": data.get("detail_url"),
    }
    with open(out_path + ".json", "w") as f:
        json.dump(meta, f, indent=2)
    return meta


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--api-key", default=os.environ.get("OPENVERSE_API_KEY"))
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--page-size", type=int, default=5)
    s.add_argument("--license", default=None, help="e.g. cc0,by")
    d = sub.add_parser("download")
    d.add_argument("audio_id")
    d.add_argument("-o", "--out", required=True)
    f = sub.add_parser("fetch-slot")
    f.add_argument("slot", choices=list(SLOTS))
    f.add_argument("-o", "--out-dir", required=True)
    f.add_argument("--page-size", type=int, default=5)
    args = p.parse_args()

    if args.cmd == "search":
        print(json.dumps(search(args.query, args.page_size, args.license, args.api_key), indent=2))
    elif args.cmd == "download":
        print(json.dumps(download(args.audio_id, args.out, args.api_key), indent=2))
    elif args.cmd == "fetch-slot":
        os.makedirs(args.out_dir, exist_ok=True)
        res = search(SLOTS[args.slot], args.page_size, "cc0,by", args.api_key)
        print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
