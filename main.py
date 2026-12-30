import json
from websockets.sync.client import connect

URL = "wss://ws.kraken.com/v2"

with connect(URL) as ws:
    msg = {
        "method": "subscribe",
        "params": {"channel": "book", "symbol": ["BTC/USD"], "depth": 10},
    }
    ws.send(json.dumps(msg))

    for raw in ws:
        print(json.loads(raw))
