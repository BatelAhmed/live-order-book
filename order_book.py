from enum import Enum
from zlib import crc32

def digits(number: float, places: int) -> str:
    """
    Turn a number into just its digits, like 0.05 to "5000000".

    Args:
        number: the price or quantity
        places: how many decimal places to use

    Returns: the digits with no dot and no zeros in front
    """
    text = f"{number:.{places}f}"
    return text.replace(".", "").lstrip("0")

class Side(Enum):
    """Which side of the book a price is on."""
    BID = "bid"
    ASK = "ask"

class OrderBook:
    """Keeps track of the current bids and asks."""

    def __init__(self) -> None:
        """
        Start with an empty book.

        Returns: None
        """
        self.bids: dict[float, float] = {}
        self.asks: dict[float, float] = {}

    def update(self, side: Side, price: float, qty: float) -> None:
        """
        Change the quantity at a price, or remove it if qty is 0.

        Args:
            side: BID or ASK
            price: the price to change
            qty: the new quantity

        Returns: None, it changes the book directly
        """
        if side == Side.BID:
            book = self.bids
        else:
            book = self.asks

        if qty == 0:
            book.pop(price, None)
        else:
            book[price] = qty

    def best_bid(self) -> float | None:
        """
        Get the highest price someone will buy at.

        Returns: the highest bid price, or None if there are no bids
        """
        if not self.bids:
            return None
        return max(self.bids)

    def best_ask(self) -> float | None:
        """
        Get the lowest price someone will sell at.

        Returns: the lowest ask price, or None if there are no asks
        """
        if not self.asks:
            return None
        return min(self.asks)
    
    def spread(self) -> float | None:
        """
        Get the gap between the best ask and best bid.

        Returns: best ask minus best bid, or None if a side is empty
        """
        bid = self.best_bid()
        ask = self.best_ask()
        if bid is None or ask is None:
            return None
        return ask - bid

    def trim(self, depth: int) -> None:
        """
        Only keep the best prices on each side.

        Args:
            depth: how many prices to keep per side

        Returns: None
        """
        for price in sorted(self.bids, reverse=True)[depth:]:
            del self.bids[price]
        for price in sorted(self.asks)[depth:]:
            del self.asks[price]

    def checksum(self) -> int:
        """
        Turn the top 10 asks and bids into one number to compare with Kraken.

        Returns: the crc32 checksum of the book
        """
        text = ""
        for price in sorted(self.asks)[:10]:
            text += digits(price, 1) + digits(self.asks[price], 8)
        for price in sorted(self.bids, reverse=True)[:10]:
            text += digits(price, 1) + digits(self.bids[price], 8)
        return crc32(text.encode())

def main() -> None:
    """
    Try a few updates and print the book.

    Returns: None
    """
    book = OrderBook()
    book.update(Side.BID, 100.0, 2.0)
    book.update(Side.BID, 101.0, 1.0)
    book.update(Side.BID, 100.0, 0)
    book.update(Side.ASK, 102.0, 0)
    print(book.bids)
    print(book.asks)

if __name__ == "__main__":
    main()