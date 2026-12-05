# Done: Bitcoin Price Call

## What was built

A make.fun bounty entry for "Bitcoin Price Call: one number, one case". It is a lone BTC market call written in four moves:

1. Where price is at 21:00 WIB ($44,500).
2. Intraday evidence: the OKX flush to $41,540 and the bounce to $44,900 by 13:51.
3. Why the bounce stalls: supply at $44,700-$45,500, the day still at -13%, no confirmed bottom.
4. Invalidation: a clean break over $45,500 flips the call to $47,000.

`main.py` stores that text in one constant. It reads `MAKEFUN_OUTPUT_DIR` (default `/output`), creates the folder, and writes `entry.txt` with exactly one trailing newline. It raises an error if the text ever goes over 280 characters. Only the Python standard library is used.

Files: `main.py`, `LICENSE` (MIT, ardikusuma25), `.makefun/owner.json`, `README.md` (with the three required badges), `.gitignore` (`__pycache__/`, `/output/`).

## Verification

Ran with `MAKEFUN_OUTPUT_DIR` pointing to a scratch directory, once before and once after the final edit to `main.py`:

- `entry.txt` was created.
- Its contents match the judged text exactly, byte for byte, with a single final newline.
- Character count: **274**, which is within the 280-character limit.
