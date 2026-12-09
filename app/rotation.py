"""Narrative rotation math for Tidepool.

Pure functions over sector market-cap history. Share is each sector's market
cap divided by the total tracked universe (mapped sectors + unmapped rest),
so shares always sum with the unmapped lane to 100%.
"""

SECTOR_CATEGORIES = {
    "AI": ["artificial-intelligence"],
    "DePIN": ["depin"],
    "Payments": ["payment-solutions"],
    "RWA": ["real-world-assets-rwa"],
    "Memecoins": ["meme-token"],
    "DeFi": ["decentralized-finance-defi"],
    "Gaming": ["gaming"],
    "Liquid Staking": ["liquid-staking-tokens"],
}


def verdict(change_pp):
    if change_pp >= 0.30:
        return "Rising"
    if change_pp <= -0.30:
        return "Fading"
    return "Holding"


def build_board(sectors, unmapped_b):
    """sectors: [{name, mcap_history_usd_b[15], volume_24h_usd_b}] -> board dict."""
    totals = []
    days = len(sectors[0]["mcap_history_usd_b"])
    for d in range(days):
        totals.append(sum(s["mcap_history_usd_b"][d] for s in sectors) + unmapped_b)
    rows = []
    for s in sectors:
        hist = s["mcap_history_usd_b"]
        start = len(hist) - 8 if len(hist) >= 8 else 0
        share_now = 100.0 * hist[-1] / totals[-1]
        share_7d = 100.0 * hist[start] / totals[start]
        share_hist = [round(100.0 * hist[d] / totals[d], 3) for d in range(days)]
        change_pp = share_now - share_7d
        mcap_change_7d = 100.0 * (hist[-1] / hist[start] - 1)
        momentum = round(change_pp * 10 + mcap_change_7d * 0.5, 2)
        rows.append({
            "name": s["name"],
            "coingecko_categories": s.get("coingecko_categories", []),
            "mcap_usd_b": round(hist[-1], 3),
            "volume_24h_usd_b": s.get("volume_24h_usd_b"),
            "share_now_pct": round(share_now, 3),
            "share_7d_ago_pct": round(share_7d, 3),
            "change_pp_7d": round(change_pp, 3),
            "mcap_change_7d_pct": round(mcap_change_7d, 2),
            "momentum": momentum,
            "verdict": verdict(change_pp),
            "share_history_pct": share_hist,
        })
    rows.sort(key=lambda r: r["change_pp_7d"], reverse=True)
    mapped_share = round(sum(r["share_now_pct"] for r in rows), 3)
    return {
        "rows": rows,
        "universe_mcap_usd_b": round(totals[-1], 3),
        "mapped_share_pct": mapped_share,
        "unmapped_share_pct": round(100.0 - mapped_share, 3),
        "sectors_mapped": len(rows),
        "top_gainer": rows[0]["name"],
        "top_rotation_pp": rows[0]["change_pp_7d"],
        "biggest_fader": rows[-1]["name"],
        "biggest_fade_pp": rows[-1]["change_pp_7d"],
    }


def build_recap(board, mode_label, date_label, period="7 days"):
    """Deterministic daily recap written from the board numbers only."""
    rows = board["rows"]
    top, second, fader = rows[0], rows[1], rows[-1]
    rising = [r["name"] for r in rows if r["verdict"] == "Rising"]
    headline = (
        f"{top['name']} is taking share: {top["change_pp_7d"]:+.2f}pp in {period} "
        f"to {top['share_now_pct']:.1f}% of the tracked narrative universe."
    )
    bullets = [
        f"{top['name']} market cap {top['mcap_change_7d_pct']:+.1f}% over the period; "
        f"momentum {top['momentum']:+.1f}, the strongest rotation on the board.",
        f"{second['name']} follows at {second['change_pp_7d']:+.2f}pp "
        f"({second['share_now_pct']:.1f}% share, {second['verdict'].lower()}).",
        f"{fader['name']} is giving share back: {fader['change_pp_7d']:.2f}pp to "
        f"{fader['share_now_pct']:.1f}%, market cap {fader['mcap_change_7d_pct']:+.1f}% over the period.",
    ]
    verdict_line = (
        f"{len(rising)} of {board['sectors_mapped']} mapped narratives are rising "
        f"({', '.join(rising) if rising else 'none'}); the "
        f"{board['sectors_mapped']} mapped sectors are the tracked universe "
        f"({board['mapped_share_pct']:.1f}% accounted, other overlapping "
        f"categories excluded)."
    )
    text = "\n".join(
        [f"Solana Narrative Rotation - {date_label} ({mode_label})", headline, ""]
        + [f"- {b}" for b in bullets]
        + ["", verdict_line, "", "Data by CoinGecko API - Tidepool"]
    )
    return {"headline": headline, "bullets": bullets, "verdict": verdict_line, "text": text}
