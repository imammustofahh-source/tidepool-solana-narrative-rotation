#!/usr/bin/env python3
"""Cache a fresh CoinGecko categories snapshot for the public dashboard.

Reads COINGECKO_API_KEY from the environment or a local .env file. The key is
used only as a request header and is never written to disk or printed.
"""
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coingecko

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env():
    path = os.path.join(ROOT, ".env")
    if os.path.exists(path):
        for line in open(path):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def main():
    load_env()
    categories = coingecko.fetch_categories()
    wanted = {cid for ids in coingecko.SECTOR_CATEGORIES.values() for cid in ids}
    rows = [{k: c.get(k) for k in ("id", "name", "market_cap",
                                   "market_cap_change_24h", "volume_24h", "updated_at")}
            for c in categories if c.get("id") in wanted]
    snap = {
        "mode": "snapshot",
        "source": "CoinGecko API /coins/categories",
        "fetched_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "attribution": "Data by Coingecko API",
        "categories": rows,
    }
    out = os.path.join(ROOT, "data", "snapshot.json")
    with open(out, "w") as f:
        json.dump(snap, f, indent=2)
    print(f"cached {len(rows)} categories at {snap['fetched_at_utc']}")


if __name__ == "__main__":
    main()
