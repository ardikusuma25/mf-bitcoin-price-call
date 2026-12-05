# Bitcoin Price Call: one number, one case

[![make.fun bounty](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/ardikusuma25/mf-bitcoin-price-call/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/ardikusuma25/mf-bitcoin-price-call/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

A single BTC market call written the way a desk note would read: where price sits at 21:00 WIB, the intraday story (the OKX flush to $41,540 and the bounce to $44,900), the reason the bounce is expected to stall (supply at $44,700-$45,500 while the day is still -13% and no bottom is confirmed), and the condition that would flip the call, a clean break over $45,500 toward $47,000.

## Running

```sh
python3 main.py
```

The script reads `MAKEFUN_OUTPUT_DIR` (falls back to `/output`), creates the folder if needed, and writes the call to `entry.txt` with a single trailing newline. It refuses to write anything longer than the 280-character limit. It uses only the Python standard library.

## Contents

- `main.py`: the entry generator
- `LICENSE`: MIT license, held by ardikusuma25
- `.makefun/owner.json`: claim wallet
