#!/usr/bin/env python3
"""Generate the clearly-labelled SAMPLE dataset for Tidepool.

Deterministic, realistic-shaped sector market caps for 8 Solana narrative
sectors over 15 daily points. This is sample data for development and demo
only; the UI labels it SAMPLE on every screen. Live mode replaces it with
CoinGecko API category data when COINGECKO_API_KEY is set.
"""
import json
import math
import os

SECTORS = [
    # name, category ids on CoinGecko, start mcap $B, daily drift, wave amp, phase
    ("AI", ["artificial-intelligence"], 18.4, 0.011, 0.05, 0.0),
    ("DePIN", ["depin"], 9.6, 0.007, 0.04, 1.3),
    ("Payments", ["payment-solutions"], 12.1, 0.004, 0.03, 2.1),
    ("RWA", ["real-world-assets-rwa"], 7.8, 0.014, 0.045, 0.7),
    ("Memecoins", ["meme-token"], 21.5, -0.012, 0.05, 3.0),
    ("DeFi", ["decentralized-finance-defi"], 26.9, 0.002, 0.035, 1.9),
    ("Gaming", ["gaming"], 6.3, -0.009, 0.05, 2.6),
    ("Liquid Staking", ["liquid-staking-tokens"], 14.7, 0.005, 0.025, 0.4),
]
DAYS = 15
UNMAPPED_B = 38.0  # rest of Solana ecosystem market cap not in mapped sectors


def main():
    sectors = []
    for name, cat_ids, start, drift, amp, phase in SECTORS:
        history = []
        for d in range(DAYS):
            value = start * ((1 + drift) ** d) * (1 + amp * math.sin(phase + d / 2.7))
            history.append(round(value, 3))
        sectors.append({
            "name": name,
            "coingecko_categories": cat_ids,
            "mcap_history_usd_b": history,
            "volume_24h_usd_b": round(history[-1] * 0.082, 3),
        })
    payload = {
        "mode": "sample",
        "label": "SAMPLE DATA - not live market data",
        "days": DAYS,
        "unmapped_mcap_usd_b": UNMAPPED_B,
        "sectors": sectors,
    }
    out = os.path.join(os.path.dirname(__file__), "..", "data", "sample_sectors.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(payload, f, indent=2)
    print("wrote", os.path.normpath(out))


if __name__ == "__main__":
    main()
