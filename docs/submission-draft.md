# Superteam submission draft — Tidepool (BELUM disubmit)

Track: Long Tail — Analytics, Data & Media with CoinGecko Data
Listing: https://superteam.fun/earn/listing/long-tail-analytics-data-and-media-with-coingecko-data/
Deadline: 15 Dec 2026, 23:59 UTC (= 16 Dec 2026, 06:59 WIB)
Status per 9 Dec 2026: draft only. Final submit decision is QUINZA's, after
the multi-day snapshot archive is built (daily refresh through 15 Dec).

## Fields (copy-paste ready, English)

**Project name:** Tidepool — Solana Narrative Rotation

**Tagline:** See which Solana narrative tide is rising before it peaks.

**Short description:**
Tidepool tracks 8 Solana narrative sectors (AI, DePIN, Payments, RWA,
Memecoins, DeFi, Gaming, Liquid Staking) as shares of one tracked universe,
shows who is gaining or giving back share in percentage points, and writes a
daily recap from the numbers that a newsletter writer or trader can copy and
publish in ten seconds.

**Long description:**
Every morning, Solana traders and newsletter writers ask one question: which
narrative is actually gaining share? Raw category market caps don't answer
that — share rotation does. Tidepool maps 8 narrative sectors from CoinGecko
categories and treats them as one tracked universe (100% accounting, nothing
double-counted, everything else explicitly unmapped). For each sector it
shows share now, share change in percentage points, market cap, momentum,
and a Rising / Holding / Fading verdict, with a sector detail view showing
the exact CoinGecko category behind every number. The daily recap is
generated deterministically from board numbers only — headline, three
evidence bullets, one verdict line — ready to copy into a morning note.
Beside the market sits chain time: live Solana mainnet slot and epoch from
public RPC, plus a read-only wallet balance lookup. Honesty is a feature:
snapshot data is timestamp-labelled, the rotation basis (24 hours) and the
global-category limitation are declared on screen, and history is a dated
snapshot archive that grows one real day at a time and is never backfilled.
Data by CoinGecko API appears on every screen.

**Live app / demo:**
https://imammustofahh-source.github.io/tidepool-solana-narrative-rotation/

**Public GitHub repo:**
https://github.com/imammustofahh-source/tidepool-solana-narrative-rotation

**Demo video (2:08, English voiceover + burned-in captions):**
https://imammustofahh-source.github.io/tidepool-solana-narrative-rotation/tidepool-demo-final.mp4
⚠️ Listing says demo video on **YouTube, Loom or X**, viewable by anyone with
the link. Before submitting, upload `docs/tidepool-demo-final.mp4` to one of
those (e.g. an X post from @vellope2350891 tagging @coingecko_api and
@superteam, or YouTube unlisted) and paste that URL in the form. Keep the
Pages MP4 as backup link in the description.

**How CoinGecko API is used:**
CoinGecko category data is the product's market engine. Tidepool calls
`GET /coins/categories` on the Analyst base URL
(`https://pro-api.coingecko.com/api/v3`, key via `x-cg-pro-api-key` header
from server environment only — never in the repo or browser). Eight sectors
are mapped from category IDs (`artificial-intelligence`, `depin`,
`payment-solutions`, `real-world-assets-rwa`, `meme-token`,
`decentralized-finance-defi`, `gaming`, `liquid-staking-tokens`). Category
market cap and `market_cap_change_24h` drive share, share change (pp),
momentum, verdicts, sector detail, and every sentence of the daily recap.
The public demo runs key-free on a timestamp-labelled cached snapshot that
is refreshed daily and archived by date. Attribution "Data by CoinGecko
API" is shown on every screen.

**How Solana is used:**
Live Solana mainnet state is read from public RPC
(`https://api.mainnet-beta.solana.com`): current slot, epoch, and
slot-in-epoch progress, displayed beside the rotation board so a recap can
be anchored to chain time. Wallet lookup is read-only — paste any Solana
address and Tidepool reads its SOL balance via `getBalance`. No
transactions, no signing, no deposits, no wallet connection required. The
sector set, recap framing, and chain-time panel are built Solana-first for
Solana narrative watchers.

**X account:** @vellope2350891
**Build-in-public post:**
https://x.com/vellope2350891/status/2130544464943095970
**Superteam Earn profile:** https://superteam.fun/earn/t/imam-mustofah
**GitHub:** https://github.com/imammustofahh-source
**Track / category:** Analytics, Data & Media (Long Tail)
**Built during hackathon:** Yes — built from 9 Dec 2026, inside the
1–15 Dec 2026 window; winner blueprint written before coding
(`WINNER-BLUEPRINT.md` in repo).

## Listing requirements checked 9 Dec 2026 (official listing page)

- Live app/demo link ✔ (GitHub Pages, key-free snapshot mode)
- Public GitHub repo ✔
- Demo video up to 3 minutes on YouTube, Loom or X, viewable by anyone with
  the link — video done (2:08), **upload to X/YouTube/Loom still needed**
- README with setup steps + `.env.example` (no real keys) ✔
- README "How CoinGecko API is used" + "How Solana is used" sections ✔
- 2–4 screenshots or GIFs in README ✔ (4; data-faithful renders of the same
  snapshot the live UI serves — see honest note below)
- CoinGecko attribution wherever data is shown ✔ (every screen/card/footer)
- One project, one track ✔ (Analytics, Data & Media only)
- CoinGecko API core to the product ✔; Solana use required ✔ (mainnet RPC
  slot/epoch + read-only wallet lookup)
- Never commit API keys; leaked keys or fabricated results = out ✔ (key
  only in secure connector; grep-clean repo; snapshot-labelled data)
- Not considered: slides/mock-ups/concept video without working build,
  mention-only CoinGecko use, Builder Kit recipe reskin, leaked keys,
  fabricated results, same project in several tracks — none apply.
- Prizes: 1st $3,000 USDC + 1-yr Lite plan; 2nd $2,000 + Lite; 3rd $1,250 +
  Lite; 4th/5th Analyst plan only (no cash). Announcement 22 Dec; plan
  activation email within 14 days of announcement if placed.

## Can the submission be edited after submitting?

**Unverified.** The official listing page says nothing about editing after
submit. Superteam Earn's FAQ lists the question "Can I make changes to my
submission after submitting it?" but the answer text could not be fetched.
Treat the form as final once sent: submit late (after the 15 Dec snapshot
refresh) rather than early, and double-check every URL in an incognito
window first. If the form itself shows an edit option after submitting,
that is a bonus, not a plan.

## Form checklist (fields the form may ask)

- [ ] Project name / title
- [ ] Tagline or one-line description
- [ ] Long description (above)
- [ ] Live demo URL (Pages link, opens without login)
- [ ] GitHub repo URL (public)
- [ ] Demo video URL (**X/YouTube/Loom upload — do before submit**)
- [ ] Track selection: Analytics, Data & Media
- [ ] Team members / solo (IMAM MUSTOFAH)
- [ ] X username: vellope2350891
- [ ] Telegram (only if the form asks — confirm with QUINZA, do not invent)
- [ ] Payout wallet (Phantom CcBG…wmYG — confirm full address with QUINZA
      at submit time; never paste seed phrase anywhere)
- [ ] Eligibility answers: built during hackathon ✔, CoinGecko API core ✔,
      Solana used ✔, one track ✔
- [ ] Screenshots upload if the form asks (use `screenshots/1–4.png`)

## Honest limitations to keep declared

- Rotation basis is 24 hours (`market_cap_change_24h`), not week-on-week;
  sector chart shows exactly two points (24h ago → now).
- Category market caps are global CoinGecko totals, not Solana-only caps.
- History is a dated snapshot archive started 9 Dec 2026, refreshed daily;
  by submit day it should hold ~7 dated snapshots.
- README screenshots and demo-video screens are data-faithful renders from
  the same snapshot as the live UI (no browser available in the build
  environment for true UI captures); the live demo itself is the real UI.
- Demo video narration is AI voiceover (English) over captioned screens,
  not a screen recording.

## Recommended submit timing

15 Dec 2026, afternoon WIB (after that day's snapshot refresh + final
README/video check), well before the 23:59 UTC deadline. Do not submit
before the video is uploaded to X/YouTube/Loom and every link is verified
logged-out.
