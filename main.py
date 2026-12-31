import json
import time
from websockets.exceptions import WebSocketException
from websockets.sync.client import connect
from order_book import OrderBook, Side

URL = "wss://ws.kraken.com/v2"
DEPTH = 10
WAIT = 3

def apply_changes(book: OrderBook, data: dict) -> None:
    """
    Put the new prices from Kraken into the book.

    Args:
        book: the order book to change
        data: the bids and asks from one message

    Returns: None, it changes the book directly
    """
    for level in data["bids"]:
        book.update(Side.BID, level["price"], level["qty"])
    for level in data["asks"]:
        book.update(Side.ASK, level["price"], level["qty"])
    book.trim(DEPTH)

def show(book: OrderBook) -> None:
    """
    Print the top prices on each side as a table.

    Args:
        book: the order book to print

    Returns: None
    """
    bids = sorted(book.bids.items(), reverse=True)
    asks = sorted(book.asks.items())

    # clears the terminal so the table updates in place
    print("\033[H\033[J", end="")
    print("BTC/USD")
    print(f"{'#':>2} {'bid qty':>12} {'bid':>10}   {'ask':>10} {'ask qty':>12}")
    for i, (bid, ask) in enumerate(zip(bids, asks), start=1):
        print(f"{i:>2} {bid[1]:>12.8f} {bid[0]:>10.1f}   {ask[0]:>10.1f} {ask[1]:>12.8f}")
    print(f"spread {book.spread():.2f}")

def main() -> None:
    """
    Connect to Kraken and print the book, and reconnect if it drops.

    Returns: None
    """
    good = 0
    bad = 0
    request = {
        "method": "subscribe",
        "params": {"channel": "book", "symbol": ["BTC/USD"], "depth": DEPTH},
    }
    while True:
        # start with an empty book, kraken sends the full one when we connect
        book = OrderBook()
        try:
            with connect(URL) as ws:
                ws.send(json.dumps(request))

                for raw in ws:
                    msg = json.loads(raw)
                    # skip heartbeats and status messages
                    if msg.get("channel") != "book":
                        continue
                    data = msg["data"][0]
                    apply_changes(book, data)
                    if book.checksum() != data["checksum"]:
                        # book is wrong, so reconnect and get a new one
                        bad += 1
                        break
                    good += 1
                    show(book)
                    print(f"checksums: {good} good, {bad} bad")
        except (WebSocketException, OSError):
            print("lost connection")

        print(f"reconnecting in {WAIT} seconds")
        time.sleep(WAIT)
        print(f"checksums: {good} good, {bad} bad")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("stopped")