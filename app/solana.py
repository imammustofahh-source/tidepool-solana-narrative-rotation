"""Read-only Solana mainnet access for Tidepool.

Public RPC reads only: slot, epoch, health, and wallet balance lookup.
No transactions, no signing, no deposits. A wallet address is only read.
"""
import json
import os
import re
import urllib.request

RPC_URL = os.environ.get("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")
ADDRESS_RE = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")


def rpc(method, params=None, opener=None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method,
                       "params": params or []}).encode()
    req = urllib.request.Request(RPC_URL, data=body,
                                 headers={"Content-Type": "application/json"})
    open_fn = opener or urllib.request.urlopen
    last = None
    for _ in range(2):
        try:
            with open_fn(req, timeout=15) as resp:
                payload = json.loads(resp.read().decode())
            break
        except Exception as e:  # public RPC occasionally drops a connection
            last = e
    else:
        raise last
    if "error" in payload:
        raise RuntimeError(f"Solana RPC error: {payload['error']}")
    return payload.get("result")


def network_status(opener=None):
    slot = rpc("getSlot", opener=opener)
    epoch = rpc("getEpochInfo", opener=opener)
    return {
        "network": "mainnet-beta",
        "slot": slot,
        "epoch": epoch.get("epoch") if isinstance(epoch, dict) else None,
        "slot_index": epoch.get("slotIndex") if isinstance(epoch, dict) else None,
        "slots_in_epoch": epoch.get("slotsInEpoch") if isinstance(epoch, dict) else None,
        "read_only": True,
    }


def wallet_balance(address, opener=None):
    if not ADDRESS_RE.match(address or ""):
        raise ValueError("invalid Solana address")
    result = rpc("getBalance", [address], opener=opener)
    lamports = result.get("value") if isinstance(result, dict) else None
    return {
        "address": address,
        "lamports": lamports,
        "sol": round(lamports / 1e9, 6) if lamports is not None else None,
        "read_only": True,
    }
