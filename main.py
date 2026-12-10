#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price call for Friday 2026-12-11 and the single catalyst behind it.
Stdlib only, no network, no secrets.
"""

import os

ENTRY = "Bitcoin closes Friday at $50,500 as spot ETF inflows carry its 4.7% surge straight through $50,000."


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
