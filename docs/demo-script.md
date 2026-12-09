# Demo video — final script & shot list (max 3:00)

Live UI: https://imammustofahh-source.github.io/tidepool-solana-narrative-rotation/
Snapshot in frame: 2026-12-09T05:25:42Z · Data by CoinGecko API on every screen.
Numbers below are from that snapshot; re-read them off the board if the
snapshot is refreshed before recording.

| Time | Shot (live UI) | Narration (EN) |
|---|---|---|
| 0:00–0:13 | Hero + snapshot banner, slow scroll to KPI strip | "Every morning, Solana traders and newsletter writers ask one question: which narrative is actually gaining share? Tidepool answers it in ten seconds." |
| 0:13–0:48 | KPI strip + full rotation board, 8 sectors | "Eight narrative sectors — AI, DePIN, Payments, RWA, Memecoins, DeFi, Gaming, Liquid Staking — as shares of one tracked universe. Right now RWA is taking share: plus 0.59 points in 24 hours, to 43.2 percent. DeFi is giving share back, minus 0.29. The eight mapped sectors are the whole universe — nothing double-counted." |
| 0:48–1:06 | Click RWA row → sector detail chart (24h ago → now) | "Click any sector for the numbers behind the verdict: share path, market cap, volume, and the exact CoinGecko category it maps from. Two honest points — 24 hours ago and now. Nothing invented in between." |
| 1:06–1:21 | Daily recap card, click Copy, paste into a draft | "The daily recap is written from the board numbers only — headline, three evidence bullets, one verdict line. Copy, paste, publish. A writer's morning note in ten seconds." |
| 1:21–1:38 | Solana live panel; paste a wallet address, look up balance | "Chain time sits beside the market: live mainnet slot and epoch from public RPC, and a read-only wallet balance lookup. No transactions, no signing, no deposits — addresses are only read." |
| 1:38–1:58 | Filter buttons (Rising only), history + methodology/limitations cards | "And the honesty panel: rotation is a 24-hour basis, categories are global totals — not Solana-only caps — and history is a dated snapshot archive that grows one real day at a time. Data by CoinGecko API, on every screen." |
| 1:58–2:08 | Back to hero + live URL | "Tidepool — see which Solana narrative tide is rising before it peaks. Try the live demo; link below." |

## Assets

- `docs/tidepool-demo-final.mp4` — final cut (2:08): English AI voiceover
  (female, Aria) reading the narration column, timed to each scene, over
  the captioned render. Live at
  https://imammustofahh-source.github.io/tidepool-solana-narrative-rotation/tidepool-demo-final.mp4
  Listing requires YouTube/Loom/X for the submitted video link, so upload
  this file there before submitting.
- `docs/tidepool-demo.mp4` — captioned silent render (2:08) built by
  `app/make_demo_video.py` from the same snapshot data as the live UI.
  Screens are data-faithful renders, not a browser screen recording (no
  usable browser in the build environment).
- Screenshots: `screenshots/1-board.png` … `4-filter-methodology.png`
  (regenerate with `python3 app/make_screenshots.py` after each refresh).
