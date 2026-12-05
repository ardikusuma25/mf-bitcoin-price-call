"""make.fun bounty entry: Bitcoin price call (one number, one case).

Writes the judged market call to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""
from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS = 280

# The judged call, verbatim. Re-derived from scratch at 14:18 WIB from a
# three-source check (OKX, CoinGecko, Kraken): the bounce off the $41,540
# flush has stalled twice under the $44,700-$45,500 ceiling, so the call is
# a small sag from spot, with the same $45,500 invalidation.
CALL = (
    "BTC at 21:00 WIB: $44,600. At 14:18 OKX showed $44,975, CoinGecko "
    "$44,861, Kraken $44,895 — the bounce off $41,540 has stalled twice "
    "under the $44,700-$45,500 ceiling, day still -12%, so it sags here. "
    "A clean break over $45,500 flips my call to $47,000."
)


def main() -> None:
    if len(CALL) > MAX_CHARS:
        raise SystemExit(f"entry is {len(CALL)} chars, limit is {MAX_CHARS}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")
    print(f"wrote {len(CALL)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
