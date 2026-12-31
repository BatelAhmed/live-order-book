# live order book

Shows the top 10 bids and asks for Bitcoin (BTC/USD) in your terminal, live from Kraken's WebSocket feed.

https://github.com/user-attachments/assets/9632cafb-34b6-4b80-9291-ba1d63ee2eea
## how it works

Kraken sends the full top 10 once when you connect. After that it only sends what changed, so the program has to keep its own copy of the book and update it with every message.

- `main.py` connects to Kraken, reads the messages and prints the table
- `order_book.py` has the `OrderBook` class that stores the bids and asks
- `test_order_book.py` tests the checksum with the example from Kraken's docs

If a quantity comes in as 0, that price gets removed. If a price falls out of the top 10, Kraken doesn't tell you, so the book gets trimmed back to 10 after every update.

## how I know it's right

Kraken sends a checksum with every update. I build the same checksum from my copy of the book and compare the two. If they don't match, my book is wrong.

On a live run it matched 10,258 out of 10,258 updates. The count shows under the table while it runs.

## run it

```
git clone https://github.com/BatelAhmed/live-order-book.git
cd live-order-book
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

Needs Python 3.10 or newer. No Kraken account needed. Ctrl+C to stop.

To run the test:

```
python test_order_book.py
```

## not done yet

- reconnect if the connection drops
- other coins (the checksum is set up for BTC/USD decimals right now)