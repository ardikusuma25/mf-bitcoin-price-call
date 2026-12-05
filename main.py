"""make.fun bounty entry: Bitcoin price call (one number, one case).

Writes the judged market call to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""
from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS = 280

# The judged call, verbatim. Shown at 21:00 WIB with the OKX flush/bounce as
# evidence, a stall thesis at the $44,700-$45,500 supply, and an invalidation.
CALL = (
    "BTC at 21:00 WIB: $44,500. It flushed to $41,540 on OKX today and bounced "
    "to $44,900 by 13:51, but it is pressing the $44,700-$45,500 supply zone "
    "with the day still -13% and no confirmed bottom, so the bounce stalls "
    "here. A clean break over $45,500 flips my call to $47,000."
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
