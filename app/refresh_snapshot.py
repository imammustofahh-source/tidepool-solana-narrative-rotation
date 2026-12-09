#!/usr/bin/env python3
"""Cache a fresh CoinGecko categories snapshot for the public dashboard.

Two key-safe routes:
  python3 app/refresh_snapshot.py
      Reads COINGECKO_API_KEY from the environment or a local .env file.
      The key is used only as a request header, never written or printed.
  python3 app/refresh_snapshot.py --categories-file /tmp/categories.json
      Uses a categories JSON already fetched through a secure connector
      (no key ever touches this repo). This is the daily refresh route.

Writes data/snapshot.json plus a dated archive data/history/YYYY-MM-DD.json
(UTC date of fetch), so multi-day history accumulates from real snapshots
only and is never backfilled.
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


def write_snapshot(categories):
    wanted = {cid for ids in coingecko.SECTOR_CATEGORIES.values() for cid in ids}
    rows = [{k: c.get(k) for k in ("id", "name", "market_cap",
                                   "market_cap_change_24h", "volume_24h", "updated_at")}
            for c in categories if c.get("id") in wanted]
    if len(rows) != len(wanted):
        raise RuntimeError(f"expected {len(wanted)} mapped categories, got {len(rows)}")
    now = datetime.datetime.now(datetime.timezone.utc)
    snap = {
        "mode": "snapshot",
        "source": "CoinGecko API /coins/categories",
        "fetched_at_utc": now.isoformat(timespec="seconds"),
        "attribution": "Data by CoinGecko API",
        "categories": rows,
    }
    hist_dir = os.path.join(ROOT, "data", "history")
    os.makedirs(hist_dir, exist_ok=True)
    for out in (os.path.join(ROOT, "data", "snapshot.json"),
                os.path.join(hist_dir, now.date().isoformat() + ".json")):
        with open(out, "w") as f:
            json.dump(snap, f, indent=2)
            f.write("\n")
    print(f"cached {len(rows)} categories at {snap['fetched_at_utc']} "
          f"(+ history/{now.date().isoformat()}.json)")
    return snap


def main(argv):
    if "--categories-file" in argv:
        path = argv[argv.index("--categories-file") + 1]
        with open(path) as f:
            categories = json.load(f)
    else:
        load_env()
        categories = coingecko.fetch_categories()
    write_snapshot(categories)


if __name__ == "__main__":
    main(sys.argv[1:])
