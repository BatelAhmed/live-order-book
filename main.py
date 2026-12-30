import json
from websockets.sync.client import connect
from order_book import OrderBook, Side

URL = "wss://ws.kraken.com/v2"
DEPTH = 10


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


def main() -> None:
    """
    Connect to Kraken and print the best prices as they change.

    Returns: None
    """
    book = OrderBook()
    with connect(URL) as ws:
        request = {
            "method": "subscribe",
            "params": {"channel": "book", "symbol": ["BTC/USD"], "depth": DEPTH},
        }
        ws.send(json.dumps(request))

        for raw in ws:
            msg = json.loads(raw)
            # skip heartbeats and status messages
            if msg.get("channel") != "book":
                continue
            apply_changes(book, msg["data"][0])
            print(f"bid {book.best_bid()}  ask {book.best_ask()}  spread {book.spread():.2f}")


if __name__ == "__main__":
    main()