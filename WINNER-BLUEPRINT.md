# Winner Blueprint — Superteam Long Tail, Analytics, Data & Media

Ditulis 9 Dec 2026 sebelum coding, mengikuti Winner Imitation Plan di
`~/workspace/custom-skills/makefun-bounty-playbook/SKILL.md` (bagian dashboard).
Tiru pola, spesifikasi, dan presentasi pemenang/analog — bukan kode atau karya mereka.

## Bukti yang dipelajari (sumber publik, 9 Dec 2026)

- Listing resmi track: "The bar is insight. Show what the numbers mean, not just
  the numbers." Ide resmi #2 persis rencana kita: narrative rotation tracker —
  sektor Solana mana (AI, DePIN, payments, RWA) yang gaining market share
  week on week, dengan auto-written weekly note; data: categories with market
  data + historical market caps.
- Kriteria juri resmi: usefulness (dipakai lagi minggu depan?), CoinGecko data
  at work, execution end-to-end dari README, Solana integration bermakna,
  design + demo 3 menit yang jelas.
- Builder Kit: base URL Analyst `https://pro-api.coingecko.com/api/v3`;
  network ID onchain `solana`; recipe analytics resmi = tokenized stocks
  (category market caps → share → leaderboard → Solana pools). Recipe dengan
  skin baru TIDAK dipertimbangkan — produk harus beda nyata dari recipe.
- Aturan kit yang memengaruhi kode: setiap layar data wajib membawa atribusi
  "Data by Coingecko API"; API key bocor = keluar; README wajib setup +
  env.example + "How Coingecko API is used" + "How Solana is used".
- Analog entri Long Tail yang sudah publik (track lain): pola yang kuat =
  zero-dependency, jalan langsung dari README tanpa key, screenshot di atas
  README, metodologi dinyatakan terbuka, tidak pernah mengarang angka —
  input hilang dilaporkan "insufficient data", bukan diestimasi.
- Playbook dashboard (token radar): screenshot 1 = strip KPI bukti; papan
  padat berjenjang; detail yang jumlahnya pas; screenshot terakhir membuktikan
  filter bekerja; judul Inggris spec-sheet dengan angka benar.

## Produk

**Tidepool — Solana Narrative Rotation.** Satu kalimat mekanik:
"See which Solana narrative tide is rising before it peaks — sector share of
market cap, week-on-week rotation, and a daily recap written from the numbers."

Pengguna spesifik: penulis newsletter / trader Solana yang tiap pagi bertanya
"narasi apa yang sedang naik?" Jawaban dalam 10 detik + recap siap salin.

## Target keras (hard targets)

- 8 sektor narasi Solana terpetakan dari kategori CoinGecko: AI, DePIN,
  Payments, RWA, Memecoins, DeFi, Gaming, Liquid Staking.
- Papan rotasi: share sekarang, share 7 hari lalu, perubahan pp, momentum
  score, verdict (Rising / Holding / Fading) untuk tiap sektor; total share
  sektor terpetakan dinyatakan, sisanya "unmapped" — akuntansi penuh, tidak
  ada angka hilang.
- Strip KPI bukti di layar pertama: sektor teratas gaining, rotasi terbesar
  (pp), cakupan data (sektor terpetakan / total), mode data (live/sample),
  slot Solana live.
- Grafik riwayat share 14 hari multi-sektor + detail sektor terpilih yang
  angkanya menjumlah pas ke papan.
- Daily recap generator: teks Inggris siap salin (headline, 3 bullet bukti
  berangka, 1 kalimat verdict), dihasilkan deterministik dari data yang sama.
- Integrasi Solana nyata dan aman: baca slot/epoch/health dari RPC publik
  mainnet + lookup saldo wallet read-only (tanpa transaksi, tanpa deposit,
  tanpa tanda tangan).
- Mode data jujur: tanpa key = SAMPLE berlabel jelas di semua layar; dengan
  `COINGECKO_API_KEY` di `.env` = live dari pro-api categories. Tidak pernah
  mengarang angka live.
- Atribusi "Data by Coingecko API" di setiap layar.
- Zero dependency: Python 3.11+ stdlib saja; `python3 app/server.py` langsung
  jalan; uji otomatis `python3 app/test_app.py`.

## Rencana 4 screenshot (berbeda, padat)

1. Hero + strip KPI bukti + papan rotasi penuh (gainers teratas).
2. Grafik riwayat share 14 hari + detail sektor terpilih.
3. Daily recap siap salin + panel Solana live (slot/epoch/wallet lookup).
4. Filter "Fading only" aktif membuktikan filter + strip metodologi/integritas.

## Rencana demo 3 menit

0:00 masalah ("narasi apa yang naik minggu ini?") → 0:30 papan rotasi + KPI →
1:15 klik sektor, grafik + detail → 1:45 recap harian, salin → 2:15 panel
Solana live + wallet lookup → 2:40 mode live vs sample + atribusi → 3:00 tutup.

## Yang TIDAK dilakukan

- Tidak submit ke Superteam dalam tugas ini; tidak posting X (draf saja).
- Tidak deposit/fee/trading/transaksi; wallet hanya dibaca.
- Tidak commit API key; `.env` di-gitignore, `.env.example` tanpa key asli.
- Tidak menyalin recipe tokenized-stocks; produk ini rotasi narasi + recap.
