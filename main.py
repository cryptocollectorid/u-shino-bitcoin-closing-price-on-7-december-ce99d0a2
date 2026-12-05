#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt: exactly one Bitcoin price in USD
for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence of
concrete reasoning naming the levels and flow behind that number.

The call was grounded in the live market on 6 Dec 2026 ~03:41 WIB:
Binance BTC/USDT had flushed from a $48,251 open to a $40,843 intraday low,
was trading near $43,300, with a 24h volume-weighted average price of $44,450.
The $42,647 call is the midpoint of the $40,843 flush low and the $44,450
VWAP: dip buyers absorb selling near the low, but not enough flow exists to
reclaim the breakdown level, so the close pins between the two.
"""

import os

ENTRY_TEXT = (
    "$42,647. The close pins midway between the $40,843 flush low and the "
    "$44,450 volume-weighted average as dip buyers absorb selling without "
    "enough flow to reclaim the breakdown level."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
