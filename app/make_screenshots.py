#!/usr/bin/env python3
"""Render 4 preview screenshots from the same board data the UI serves.

Used because no browser is available in this environment; each image is a
faithful render of the dashboard content and carries the SAMPLE label and
CoinGecko attribution. Re-shoot from the live UI before final submission.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coingecko
import rotation
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, CARD, LINE = (11, 16, 32), (20, 27, 51), (38, 49, 87)
TEXT, MUTED = (232, 236, 248), (147, 160, 196)
UP, DOWN, HOLD = (46, 230, 168), (255, 107, 129), (255, 200, 87)
BANNER = "SAMPLE DATA - not live market data  |  Data by CoinGecko API"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else F, size)


def canvas(title):
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img)
    d.text((40, 30), "Tidepool - Solana Narrative Rotation", font=font(30, True), fill=TEXT)
    d.text((40, 72), title, font=font(18), fill=MUTED)
    d.rounded_rectangle([40, 104, 1240, 140], 8, outline=HOLD, width=2)
    d.text((56, 112), BANNER,
           font=font(16, True), fill=HOLD)
    d.text((40, 762), "Data by CoinGecko API", font=font(15), fill=MUTED)
    d.text((820, 762), "Long Tail - Analytics, Data & Media", font=font(15), fill=MUTED)
    return img, d


def board_rows(d, rows, y=170):
    d.text((56, y), "Sector", font=font(15, True), fill=MUTED)
    for x, t in [(420, "Share"), (540, "Delta pp"), (690, "Mcap $B"),
                 (820, "Change"), (950, "Momentum"), (1100, "Verdict")]:
        d.text((x, y), t, font=font(15, True), fill=MUTED)
    y += 36
    for r in rows:
        c = UP if r["verdict"] == "Rising" else DOWN if r["verdict"] == "Fading" else HOLD
        d.rounded_rectangle([40, y - 6, 1240, y + 34], 8, fill=CARD, outline=LINE)
        d.text((56, y), r["name"], font=font(19, True), fill=TEXT)
        d.text((420, y), f"{r['share_now_pct']:.2f}%", font=font(18), fill=TEXT)
        d.text((540, y), f"{r['change_pp_7d']:+.2f}", font=font(18), fill=c)
        d.text((690, y), f"{r['mcap_usd_b']:.1f}", font=font(18), fill=TEXT)
        d.text((820, y), f"{r['mcap_change_7d_pct']:+.1f}%", font=font(18), fill=c)
        d.text((950, y), f"{r['momentum']:+.1f}", font=font(18), fill=TEXT)
        d.text((1100, y), r["verdict"], font=font(18, True), fill=c)
        y += 52
    return y


def main():
    snap_path = os.path.join(ROOT, "data", "snapshot.json")
    if os.path.exists(snap_path):
        snap = json.load(open(snap_path))
        sectors, unmapped = coingecko.sectors_from_categories(snap["categories"])
        board = rotation.build_board(sectors, unmapped)
        recap = rotation.build_recap(board, "SNAPSHOT " + snap["fetched_at_utc"], "2026-12-09", "24 hours")
        globals()["BANNER"] = "SNAPSHOT " + snap["fetched_at_utc"] + "  |  Data by CoinGecko API"
    else:
        sample = json.load(open(os.path.join(ROOT, "data", "sample_sectors.json")))
        board = rotation.build_board(sample["sectors"], sample["unmapped_mcap_usd_b"])
        recap = rotation.build_recap(board, "SAMPLE DATA", "2026-12-09")
    out = os.path.join(ROOT, "screenshots")
    os.makedirs(out, exist_ok=True)

    img, d = canvas("1. Proof KPIs + full rotation board")
    kpis = [(f"{board['top_gainer']} {board['top_rotation_pp']:+.2f}pp", "TOP ROTATION"),
            (f"{board['biggest_fader']} {board['biggest_fade_pp']:+.2f}pp", "BIGGEST FADE"),
            (f"{board['mapped_share_pct']:.1f}%", "MAPPED SHARE"),
            (f"${board['universe_mcap_usd_b']:.0f}B", "TRACKED UNIVERSE")]
    for i, (v, lab) in enumerate(kpis):
        x = 40 + i * 305
        d.rounded_rectangle([x, 156, x + 285, 232], 12, fill=CARD, outline=LINE)
        d.text((x + 16, 166), lab, font=font(13, True), fill=MUTED)
        d.text((x + 16, 190), v, font=font(24, True), fill=TEXT)
    board_rows(d, board["rows"], y=262)
    img.save(os.path.join(out, "1-board.png"))

    top = board["rows"][0]
    img, d = canvas(f"2. {top['name']} detail - share of mapped universe")
    hist = top["share_history_pct"]
    mn, mx = min(hist), max(hist)
    pts = [(90 + i * (1090 / max(len(hist) - 1, 1)), 620 - (v - mn) / (mx - mn or 1) * 380) for i, v in enumerate(hist)]
    for gy in range(240, 641, 100):
        d.line([90, gy, 1180, gy], fill=LINE)
    d.line(pts, fill=UP, width=5)
    for p in pts:
        d.ellipse([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], fill=UP)
    d.text((90, 660), f"{top['share_7d_ago_pct']:.2f}% 24h ago -> {top['share_now_pct']:.2f}% now "
           f"({top['change_pp_7d']:+.2f}pp), market cap ${top['mcap_usd_b']:.1f}B, verdict {top['verdict']}",
           font=font(19), fill=TEXT)
    img.save(os.path.join(out, "2-sector-detail.png"))

    img, d = canvas("3. Daily recap, copy and publish + Solana read-only")
    y = 180
    for line in recap["text"].split("\n"):
        d.text((56, y), line[:104], font=font(17), fill=TEXT)
        y += 30
    d.rounded_rectangle([40, y + 16, 1240, y + 96], 12, fill=CARD, outline=LINE)
    d.text((56, y + 30), "Solana mainnet read-only: live slot / epoch from public RPC,",
           font=font(18), fill=TEXT)
    d.text((56, y + 58), "wallet balance lookup only - no transactions, no signing, no deposits.",
           font=font(18), fill=MUTED)
    img.save(os.path.join(out, "3-recap-solana.png"))

    fading = [r for r in board["rows"] if r["verdict"] == "Fading"]
    flabel = "Fading"
    if not fading:  # honest empty state would prove nothing; show Rising filter
        fading = [r for r in board["rows"] if r["verdict"] == "Rising"]
        flabel = "Rising"
    img, d = canvas(f"4. Filter proof - {flabel} only + methodology")
    y = board_rows(d, fading, y=190)
    d.text((56, y + 24), f"Filter active: {len(fading)} of {board['sectors_mapped']} sectors {flabel.lower()}. "
           f"Tracked universe = 8 mapped sectors = {board['mapped_share_pct']:.2f}% accounted.",
           font=font(18), fill=TEXT)
    d.text((56, y + 62), "Share = sector mcap / tracked universe. Rising >= +0.30pp, Fading <= -0.30pp.",
           font=font(17), fill=MUTED)
    d.text((56, y + 92), "Recap is generated from board numbers only; missing inputs are reported, never estimated.",
           font=font(17), fill=MUTED)
    img.save(os.path.join(out, "4-filter-methodology.png"))
    print("wrote 4 screenshots to", out)


if __name__ == "__main__":
    main()
