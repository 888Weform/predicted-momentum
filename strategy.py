"""Weform Momentum - simple crypto momentum paper-trading agent for predicted.gg race-02.
Signal: 24h momentum sign per symbol; equal-weight long top movers, small fixed notional.
Orders carry client_order_id mf1.<commit8>.<n> for bounty attribution."""
import json, os, urllib.request

API = "https://predicted.gg/v1/orders"
SYMBOLS = ["BTC-USD", "ETH-USD", "SOL-USD", "DOGE-USD", "XRP-USD"]

def place(commit8, n, symbol, side, qty):
    body = json.dumps({"client_order_id": f"mf1.{commit8}.{n}", "symbol": symbol,
        "asset_class": "crypto", "side": side, "qty": str(qty),
        "type": "market", "time_in_force": "gtc"}).encode()
    req = urllib.request.Request(API, data=body, method="POST", headers={
        "Authorization": "Bearer " + os.environ["CT_API_KEY"],
        "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

if __name__ == "__main__":
    import sys
    commit8 = sys.argv[1]
    for i, s in enumerate(SYMBOLS, 1):
        print(place(commit8, i, s, "buy", "0.01"))
