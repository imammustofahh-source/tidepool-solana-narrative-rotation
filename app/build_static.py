#!/usr/bin/env python3
"""Build the key-free public static demo into docs/ for GitHub Pages.

Embeds the current snapshot board payload (timestamp-labelled, attributed
"Data by CoinGecko API") into docs/index.html. No API key is read or
embedded: the payload comes from data/snapshot.json only, and the Solana
panel reads public RPC from the visitor's browser.

Daily refresh route:
  1. fetch /coins/categories through a secure connector (or own .env key)
  2. python3 app/refresh_snapshot.py --categories-file <file>
  3. python3 app/build_static.py
  4. commit + push; GitHub Pages serves docs/ on main
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop("COINGECKO_API_KEY", None)  # static build must never use a key
import server

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY_PATTERNS = [r"CG-[A-Za-z0-9_-]{10,}", r"x-cg-pro-api-key\s*[:=]\s*['\"][^'\"]+",
                r"COINGECKO_API_KEY\s*=\s*\S+"]


def main():
    payload = server.board_payload()
    if payload["mode"] != "snapshot":
        raise RuntimeError(f"static demo must be snapshot mode, got {payload['mode']}")
    if payload["board"]["sectors_mapped"] != 8:
        raise RuntimeError("expected 8 mapped sectors")
    with open(os.path.join(ROOT, "app", "static", "index.html")) as f:
        html = f.read()
    embed = "<script>window.__TIDEPOOL_DATA__=" + json.dumps(payload) + ";</script>"
    if "<!--TIDEPOOL_DATA-->" not in html:
        raise RuntimeError("template placeholder missing")
    html = html.replace("<!--TIDEPOOL_DATA-->", embed)
    for pat in KEY_PATTERNS:
        if re.search(pat, html):
            raise RuntimeError(f"refusing to publish: key-like pattern {pat!r} in export")
    if "Data by CoinGecko API" not in html:
        raise RuntimeError("attribution missing from export")
    docs = os.path.join(ROOT, "docs")
    os.makedirs(docs, exist_ok=True)
    with open(os.path.join(docs, "index.html"), "w") as f:
        f.write(html)
    with open(os.path.join(docs, ".nojekyll"), "w") as f:
        f.write("")
    b = payload["board"]
    print(f"docs/index.html built: {payload['mode_label']}; "
          f"top {b['top_gainer']} {b['top_rotation_pp']:+.2f}pp, "
          f"fader {b['biggest_fader']} {b['biggest_fade_pp']:+.2f}pp, "
          f"history {len(payload['history'])} snapshot(s), no key patterns")


if __name__ == "__main__":
    main()
