#!/usr/bin/env python3
"""Offline tests: rotation math, recap, CoinGecko mapping, Solana validation."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coingecko
import rotation
import solana

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    sample = json.load(open(os.path.join(ROOT, "data", "sample_sectors.json")))
    assert sample["mode"] == "sample" and len(sample["sectors"]) == 8
    board = rotation.build_board(sample["sectors"], sample["unmapped_mcap_usd_b"])
    assert abs(board["mapped_share_pct"] + board["unmapped_share_pct"] - 100) < 0.01
    assert board["rows"][0]["change_pp_7d"] >= board["rows"][-1]["change_pp_7d"]
    for r in board["rows"]:
        assert len(r["share_history_pct"]) == 15
        assert r["verdict"] in ("Rising", "Holding", "Fading")
    recap = rotation.build_recap(board, "SAMPLE", "2026-12-09")
    assert board["top_gainer"] in recap["headline"]
    assert "Data by CoinGecko API" in recap["text"]

    fixture = [
        {"id": "artificial-intelligence", "market_cap": 20e9, "volume_24h": 1e9,
         "market_cap_change_24h": 5.0},
        {"id": "meme-token", "market_cap": 10e9, "volume_24h": 2e9,
         "market_cap_change_24h": -4.0},
        {"id": "unrelated", "market_cap": 70e9, "volume_24h": 0,
         "market_cap_change_24h": 0.0},
    ]
    sectors, unmapped = coingecko.sectors_from_categories(fixture)
    assert [s["name"] for s in sectors] == ["AI", "Memecoins"]
    assert unmapped == 0.0  # overlapping categories are never summed
    live_board = rotation.build_board(sectors, unmapped)
    assert live_board["top_gainer"] == "AI"

    # Snapshot/live mapping: exactly two honest history points (24h ago, now).
    snap = json.load(open(os.path.join(ROOT, "data", "snapshot.json")))
    s_sectors, s_unmapped = coingecko.sectors_from_categories(snap["categories"])
    assert len(s_sectors) == 8 and s_unmapped == 0.0
    s_board = rotation.build_board(s_sectors, s_unmapped)
    assert all(len(r["share_history_pct"]) == 2 for r in s_board["rows"])
    assert abs(sum(r["share_now_pct"] for r in s_board["rows"]) - 100) < 0.01
    hist_dir = os.path.join(ROOT, "data", "history")
    archives = sorted(f for f in os.listdir(hist_dir) if f.endswith(".json"))
    assert archives, "dated snapshot archive missing"
    # Static export: key-free, attributed, 8 sectors embedded.
    static = open(os.path.join(ROOT, "docs", "index.html")).read()
    assert "Data by CoinGecko API" in static and "__TIDEPOOL_DATA__" in static
    for name in ("RWA", "DeFi", "Memecoins", "AI", "DePIN", "Gaming",
                 "Payments", "Liquid Staking"):
        assert name in static, name
    import re
    assert not re.search(r"CG-[A-Za-z0-9_-]{10,}", static), "key-like string in export"

    try:
        solana.wallet_balance("not an address")
        raise AssertionError("invalid address accepted")
    except ValueError:
        pass
    print("all tests passed:",
          f"top={board['top_gainer']} {board['top_rotation_pp']:+.2f}pp",
          f"fader={board['biggest_fader']} {board['biggest_fade_pp']:+.2f}pp",
          f"mapped={board['mapped_share_pct']:.1f}%")


if __name__ == "__main__":
    main()
