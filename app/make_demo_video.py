#!/usr/bin/env python3
"""Render the captioned demo video (<=3:00) from snapshot-faithful screens.

Narration is burned in as captions over the same board data the live UI
serves; scene timings match the English voiceover in the final cut. Shot list + narration text:
docs/demo-script.md. Re-run after each snapshot refresh:
  python3 app/make_screenshots.py && python3 app/make_demo_video.py
Output: docs/tidepool-demo.mp4 (1280x720, silent audio track). Final cut
with voiceover: docs/tidepool-demo-final.mp4 (mux TTS segments at scene
starts 0/13/48/66/81/98/118s, +0.6s offset each).
"""
import datetime
import json
import os
import subprocess
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coingecko
import rotation
import solana
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, CARD, LINE = (11, 16, 32), (20, 27, 51), (38, 49, 87)
TEXT, MUTED, UP, HOLD = (232, 236, 248), (147, 160, 196), (46, 230, 168), (255, 200, 87)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W, H, CAP = 1280, 720, 118


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else F, size)


def slide(caption):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - CAP, W, H], fill=(5, 8, 18))
    y = H - CAP + 14
    for line in textwrap.wrap(caption, 92)[:3]:
        d.text((36, y), line, font=font(21), fill=TEXT)
        y += 29
    return img, d


def shot(path, caption):
    img, d = slide(caption)
    src = Image.open(path).convert("RGB")
    src.thumbnail((W - 40, H - CAP - 24))
    img.paste(src, ((W - src.width) // 2, 10))
    return img


def main():
    snap = json.load(open(os.path.join(ROOT, "data", "snapshot.json")))
    sectors, unmapped = coingecko.sectors_from_categories(snap["categories"])
    board = rotation.build_board(sectors, unmapped)
    top, fader = board["rows"][0], board["rows"][-1]
    try:
        st = solana.network_status()
        sol_line = (f"Solana mainnet slot {st['slot']:,} · epoch {st['epoch']} "
                    f"(read {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M UTC}, public RPC)")
    except Exception:
        sol_line = "Solana mainnet slot / epoch from public RPC (live in the demo)"
    scenes = []  # (image, seconds)

    img, d = slide("Every morning, Solana traders and writers ask: which narrative is "
                   "actually gaining share? Tidepool answers in ten seconds.")
    d.text((60, 150), "Tidepool", font=font(84, True), fill=TEXT)
    d.text((60, 250), "Solana Narrative Rotation", font=font(40, True), fill=UP)
    d.text((60, 330), "8 narrative sectors · share rotation · daily recap · read-only Solana panel",
           font=font(24), fill=MUTED)
    d.rounded_rectangle([60, 400, 1220, 452], 10, outline=HOLD, width=2)
    d.text((80, 414), f"SNAPSHOT {snap['fetched_at_utc']}  |  Data by CoinGecko API",
           font=font(22, True), fill=HOLD)
    scenes.append((img, 13))

    scenes.append((shot(os.path.join(ROOT, "screenshots", "1-board.png"),
                        f"Eight sectors, one tracked universe. {top['name']} is taking share: "
                        f"{top['change_pp_7d']:+.2f}pp in 24h to {top['share_now_pct']:.1f}%. "
                        f"{fader['name']} gives share back, {fader['change_pp_7d']:+.2f}pp. "
                        "Nothing double-counted."), 35))
    scenes.append((shot(os.path.join(ROOT, "screenshots", "2-sector-detail.png"),
                        "Click any sector: share path, market cap, volume, exact CoinGecko "
                        "category. Two honest points — 24h ago and now."), 18))
    scenes.append((shot(os.path.join(ROOT, "screenshots", "3-recap-solana.png"),
                        "Daily recap written from board numbers only: headline, three "
                        "evidence bullets, verdict. Copy, paste, publish."), 15))

    img, d = slide("Live mainnet slot and epoch beside the market, plus read-only "
                   "wallet lookup. No transactions, no signing, no deposits.")
    d.text((60, 120), "Solana live (read-only)", font=font(44, True), fill=TEXT)
    d.rounded_rectangle([60, 210, 1220, 330], 14, fill=CARD, outline=LINE)
    d.text((90, 245), sol_line, font=font(24), fill=UP)
    d.text((90, 290), "Wallet balance lookup via getBalance — addresses are only read.",
           font=font(22), fill=MUTED)
    d.text((60, 390), "Data by CoinGecko API", font=font(20), fill=MUTED)
    scenes.append((img, 17))

    scenes.append((shot(os.path.join(ROOT, "screenshots", "4-filter-methodology.png"),
                        "Honesty panel: 24-hour basis, global category totals (not "
                        "Solana-only caps), dated snapshot archive growing daily. "
                        "Data by CoinGecko API on every screen."), 20))

    img, d = slide("Tidepool — see which Solana narrative tide is rising before it "
                   "peaks. Try the live demo, link below.")
    d.text((60, 170), "Tidepool", font=font(72, True), fill=TEXT)
    d.text((60, 270), "imammustofahh-source.github.io/tidepool-solana-narrative-rotation",
           font=font(27, True), fill=UP)
    d.text((60, 340), "Long Tail Hackathon · Analytics, Data & Media · Data by CoinGecko API",
           font=font(23), fill=MUTED)
    scenes.append((img, 10))

    tmp = "/tmp/tidepool-demo"
    os.makedirs(tmp, exist_ok=True)
    listing = []
    for i, (img, secs) in enumerate(scenes):
        path = os.path.join(tmp, f"scene{i}.png")
        img.save(path)
        listing += [f"file '{path}'", f"duration {secs}"]
    listing.append(f"file '{os.path.join(tmp, f'scene{len(scenes)-1}.png')}'")
    with open(os.path.join(tmp, "list.txt"), "w") as f:
        f.write("\n".join(listing) + "\n")
    out = os.path.join(ROOT, "docs", "tidepool-demo.mp4")
    total = sum(s for _, s in scenes)
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0",
                    "-i", os.path.join(tmp, "list.txt"),
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
                    "-t", str(total), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-shortest", out],
                   check=True, capture_output=True, text=True)
    print(f"wrote {out} ({total}s, {os.path.getsize(out)//1024} KiB)")


if __name__ == "__main__":
    main()
