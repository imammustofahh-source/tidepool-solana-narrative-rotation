#!/usr/bin/env python3
"""Tidepool server. Python stdlib only.

Run:  python3 app/server.py            (http://127.0.0.1:8765)
Live: COINGECKO_API_KEY=... python3 app/server.py
Without a key the dashboard serves clearly-labelled SAMPLE data.
"""
import json
import os
import sys
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coingecko
import rotation
import solana

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")


def load_env():
    path = os.path.join(ROOT, ".env")
    if os.path.exists(path):
        for line in open(path):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def board_payload():
    if coingecko.api_key():
        categories = coingecko.fetch_categories()
        sectors, unmapped = coingecko.sectors_from_categories(categories)
        if not sectors:
            raise RuntimeError("no mapped CoinGecko categories returned")
        board = rotation.build_board(sectors, unmapped)
        mode, label = "live", "LIVE - CoinGecko API categories"
        basis = "share change vs 24h ago (live category snapshot)"
        period = "24 hours"
    elif os.path.exists(os.path.join(ROOT, "data", "snapshot.json")):
        with open(os.path.join(ROOT, "data", "snapshot.json")) as f:
            snap = json.load(f)
        sectors, unmapped = coingecko.sectors_from_categories(snap["categories"])
        board = rotation.build_board(sectors, unmapped)
        mode = "snapshot"
        label = f"SNAPSHOT {snap['fetched_at_utc']} - CoinGecko API categories"
        basis = "share change vs 24h ago (cached snapshot, no key in repo)"
        period = "24 hours"
    else:
        with open(os.path.join(ROOT, "data", "sample_sectors.json")) as f:
            sample = json.load(f)
        board = rotation.build_board(sample["sectors"], sample["unmapped_mcap_usd_b"])
        mode, label = "sample", "SAMPLE DATA - not live market data"
        basis = "share change vs 7 days ago (sample history)"
        period = "7 days"
    recap = rotation.build_recap(board, label, date.today().isoformat(), period)
    return {"mode": mode, "mode_label": label, "basis": basis,
            "attribution": "Data by Coingecko API",
            "board": board, "recap": recap}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_json(self, obj, status=200):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        try:
            if parsed.path == "/":
                with open(os.path.join(STATIC, "index.html"), "rb") as f:
                    body = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif parsed.path == "/api/rotation":
                self.send_json(board_payload())
            elif parsed.path == "/api/solana":
                self.send_json(solana.network_status())
            elif parsed.path == "/api/wallet":
                address = parse_qs(parsed.query).get("address", [""])[0]
                self.send_json(solana.wallet_balance(address))
            elif parsed.path == "/api/health":
                mode = "live" if coingecko.api_key() else (
                    "snapshot" if os.path.exists(os.path.join(ROOT, "data", "snapshot.json"))
                    else "sample")
                self.send_json({"ok": True, "mode": mode})
            else:
                self.send_json({"error": "not found"}, 404)
        except ValueError as e:
            self.send_json({"error": str(e)}, 400)
        except Exception as e:
            self.send_json({"error": str(e)}, 502)


if __name__ == "__main__":
    load_env()
    port = int(os.environ.get("PORT", "8765"))
    print(f"Tidepool on http://127.0.0.1:{port} mode={'live' if coingecko.api_key() else 'sample'}")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
