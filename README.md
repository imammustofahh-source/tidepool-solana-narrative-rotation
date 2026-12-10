# Tidepool — Solana Narrative Rotation

> **Contest:** Built during the Long Tail Hackathon — CoinGecko API × Superteam
> Earn · **Analytics, Data & Media** track · deadline 15 Dec 2026, 23:59 UTC.

**See which narrative tide is rising before it peaks.** Tidepool tracks 8
narrative sectors (AI, DePIN, Payments, RWA, Memecoins, DeFi, Gaming, Liquid
Staking) as shares of one tracked universe, shows who is gaining or giving
back share, and writes a daily recap from the numbers that a newsletter writer
or trader can copy and publish in ten seconds.

**Live demo (key-free snapshot mode):**
https://imammustofahh-source.github.io/tidepool-solana-narrative-rotation/
The public page embeds a timestamp-labelled CoinGecko snapshot — no API key
in the page or repo — and reads Solana mainnet slot/epoch and wallet balances
live from public RPC in the visitor's browser (read-only).

## Screenshots

Data-faithful renders from the same snapshot the live UI serves (the live
demo above is the real UI).

![Rotation board](screenshots/1-board.png)
*Proof KPIs + full rotation board, snapshot-labelled.*

![Sector detail](screenshots/2-sector-detail.png)
*Sector detail: share path and the numbers behind the verdict.*

![Daily recap and Solana panel](screenshots/3-recap-solana.png)
*Daily recap ready to copy, plus the read-only Solana mainnet panel.*

![Filter and methodology](screenshots/4-filter-methodology.png)
*Filter proof (Fading only) and the declared methodology.*

## Setup

Requirements: Python 3.11+ standard library only. No dependencies to install,
no API key needed to run the public dashboard.

```bash
python3 app/server.py
# open http://127.0.0.1:8765
```

Data modes, in priority order:

1. **Live** — if `COINGECKO_API_KEY` is set (see `.env.example`), the server
   fetches CoinGecko categories server-side. The key never reaches the
   browser or the repo.
2. **Snapshot** — otherwise the dashboard serves `data/snapshot.json`, a real
   CoinGecko categories snapshot cached with its fetch timestamp and labelled
   SNAPSHOT on every screen. This is how the public demo runs key-free.
3. **Sample** — if no snapshot exists, clearly-labelled sample data.

Refresh the snapshot daily (never commit the key). Either with your own key:

```bash
cp .env.example .env   # fill COINGECKO_API_KEY locally
python3 app/refresh_snapshot.py
```

or from a categories JSON fetched through a secure connector, so no key ever
touches this repo:

```bash
python3 app/refresh_snapshot.py --categories-file /tmp/categories.json
python3 app/build_static.py   # rebuild docs/index.html for GitHub Pages
```

Each refresh also archives `data/history/YYYY-MM-DD.json`. The history panel
shows every dated snapshot archived so far; history grows one real snapshot
per day and is never backfilled.

Tests (offline): `python3 app/test_app.py`

## How CoinGecko API is used

- Endpoint: `GET https://pro-api.coingecko.com/api/v3/coins/categories`
  (Analyst plan base URL from the Long Tail Builder Kit), key sent as the
  `x-cg-pro-api-key` header from the environment only.
- Eight narrative sectors are mapped from CoinGecko category IDs:
  `artificial-intelligence`, `depin`, `payment-solutions`,
  `real-world-assets-rwa`, `meme-token`, `decentralized-finance-defi`,
  `gaming`, `liquid-staking-tokens`.
- Category market cap and `market_cap_change_24h` drive share, share change
  in percentage points, momentum, verdict, and every sentence of the daily
  recap. Categories overlap on CoinGecko, so the tracked universe is the sum
  of the 8 mapped sectors only — never a sum of all categories.
- Every screen carries the attribution **Data by CoinGecko API**.
- Honesty rules: snapshot data is timestamp-labelled, sample data is labelled
  SAMPLE, missing inputs are reported instead of estimated, and no figure is
  fabricated. Category market caps are global category totals; Tidepool does
  not claim they are Solana-only market caps.

## How Solana is used

- Live Solana mainnet state is read from public RPC
  (`https://api.mainnet-beta.solana.com`, override with `SOLANA_RPC_URL`):
  current slot, epoch, and slot-in-epoch progress, shown beside the board so
  a recap can be anchored to chain time.
- Wallet lookup is **read-only**: paste any Solana address and Tidepool reads
  its SOL balance via `getBalance`. No transactions, no signing, no deposits,
  no wallet connection required.
- The product is built for Solana narrative watchers: the sector set, recap
  framing, and chain-time panel are Solana-first, with CoinGecko category
  data as the market engine.

## Methodology

- Share = sector market cap ÷ tracked universe (8 mapped sectors = 100%).
- Rotation = share now − share at period start, in percentage points (pp).
  Snapshot/live basis is 24 hours from `market_cap_change_24h`; sample basis
  is 7 days of sample history. The basis is printed on the board.
- Verdict: Rising ≥ +0.30pp, Fading ≤ −0.30pp, else Holding.
- Momentum = 10 × Δpp + 0.5 × period market-cap change %.
- The daily recap is generated deterministically from board numbers only:
  headline, three evidence bullets, one verdict line, attribution.

## Honest limitations

- **24-hour basis, not week-on-week yet.** CoinGecko categories expose current
  market cap and `market_cap_change_24h`, so rotation is share change vs 24h
  ago. The sector chart shows exactly two honest points (24h ago → now);
  nothing between them is invented.
- **Global categories, not Solana-only caps.** Category market caps are
  global CoinGecko category totals. Tidepool frames them for Solana
  narrative watchers and never claims they are Solana-only market caps.
- **Overlapping categories.** The tracked universe is only the sum of the 8
  mapped sectors (= 100%); every other category is excluded rather than
  double-counted.
- **History is young.** Multi-day evidence is the dated snapshot archive in
  `data/history/` (started 9 Dec 2026), refreshed daily until submission.

## Project layout

```text
app/server.py            stdlib HTTP server + JSON API
app/rotation.py          share / rotation / momentum / recap math
app/coingecko.py         CoinGecko categories client + sector mapping
app/solana.py            read-only Solana RPC (slot, epoch, balance)
app/refresh_snapshot.py  cache snapshot + dated history archive (key-safe)
app/build_static.py      build key-free docs/index.html for GitHub Pages
app/make_sample.py       regenerate the labelled sample dataset
app/make_screenshots.py  render the 4 preview screenshots
app/test_app.py          offline tests
app/static/index.html    dashboard UI
data/snapshot.json       timestamped CoinGecko snapshot (no key)
data/history/            dated snapshot archive, one file per refresh day
docs/index.html          generated static demo served by GitHub Pages
data/sample_sectors.json labelled sample fallback
docs/                    demo script + build-in-public X drafts
WINNER-BLUEPRINT.md      winner-pattern blueprint written before coding
```

## Status

MVP built 9 Dec 2026 during the hackathon window; public live demo deployed
on GitHub Pages in snapshot mode the same day. Demo video final cut (2:08,
English voiceover + captions): `docs/tidepool-demo-final.mp4`, live at
https://imammustofahh-source.github.io/tidepool-solana-narrative-rotation/tidepool-demo-final.mp4
Demo video on X: https://x.com/vellope2350891/status/2130546479588954414
Submission draft: `docs/submission-draft.md`. Remaining before submission:
refresh the snapshot daily through 15 Dec and submit through Superteam Earn
before 15 Dec 2026, 23:59 UTC.
