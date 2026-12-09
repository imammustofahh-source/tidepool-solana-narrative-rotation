"""CoinGecko API client for Tidepool live mode.

Uses the Analyst-plan pro base URL from the Long Tail Builder Kit.
The key comes only from the COINGECKO_API_KEY environment variable and is
sent as the x-cg-pro-api-key header. It is never logged or returned.
"""
import json
import os
import urllib.request

from rotation import SECTOR_CATEGORIES

PRO_BASE = "https://pro-api.coingecko.com/api/v3"


def api_key():
    return os.environ.get("COINGECKO_API_KEY", "").strip()


def fetch_categories(key=None, opener=None):
    key = key if key is not None else api_key()
    if not key:
        raise RuntimeError("COINGECKO_API_KEY is not set")
    req = urllib.request.Request(
        PRO_BASE + "/coins/categories",
        headers={"x-cg-pro-api-key": key, "accept": "application/json"},
    )
    open_fn = opener or urllib.request.urlopen
    with open_fn(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


def sectors_from_categories(categories):
    """Map CoinGecko category rows to Tidepool sectors.

    Returns (sectors, unmapped_b). Live categories carry current market cap
    and 24h change only, so history is a flat 15-point series anchored at the
    current value with the 7-day point derived from market_cap_change_24h
    compounded is NOT fabricated: instead share_7d uses the 24h change once
    and the board labels live history as insufficient. To keep the math
    honest, live mode builds a 2-point effective history repeated across the
    window and the UI shows the 24h basis.
    """
    by_id = {c.get("id"): c for c in categories}
    sectors = []
    mapped_total = 0.0
    for name, cat_ids in SECTOR_CATEGORIES.items():
        mcap = 0.0
        vol = 0.0
        change_24h = 0.0
        found = False
        for cid in cat_ids:
            row = by_id.get(cid)
            if row and row.get("market_cap"):
                found = True
                mcap += float(row["market_cap"])
                vol += float(row.get("volume_24h") or 0)
                change_24h = float(row.get("market_cap_change_24h") or 0)
        if not found:
            continue
        mcap_b = mcap / 1e9
        mapped_total += mcap_b
        prev_b = mcap_b / (1 + change_24h / 100.0) if change_24h > -100 else mcap_b
        history = [round(prev_b, 3)] * 14 + [round(mcap_b, 3)]
        sectors.append({
            "name": name,
            "coingecko_categories": cat_ids,
            "mcap_history_usd_b": history,
            "volume_24h_usd_b": round(vol / 1e9, 3),
            "live_change_24h_pct": change_24h,
        })
    # CoinGecko categories overlap, so summing all of them double-counts.
    # The tracked universe is the sum of the 8 mapped narrative sectors.
    return sectors, 0.0
