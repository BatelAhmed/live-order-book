from enum import Enum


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