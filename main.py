#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — entry 2 (fade).

Writes a one-sentence BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt: direction, key catalyst, exact invalidation level.

Thesis (built Dec 8, 2026 ~23:30 WIB from live market data):
BTC closed Monday near $48,094, then slid to ~$46,385 intraday as the
weekend relief rally faded. The Fed's 25bp hike tomorrow is 95-99%
priced in, so the hike itself is not the trade — the 2027 dot plot is.
A hawkish dot plot with 10-year yields pushing past 5.1% unwinds the
relief rally and sends BTC toward $44,200. The call dies on a daily
close above $48,800, just above Monday's rejection zone.
"""

CALL = (
    "BTC fades to $44,200 tomorrow as the Fed's 25bp hike lands with a "
    "hawkish 2027 dot plot and 10-year yields push past 5.1%, unwinding "
    "the weekend relief rally; the call dies on a daily close above $48,800."
)

import os
import re

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def build_call() -> str:
    """Return the entry text, validated against the gate (1-400 chars)."""
    text = CALL.strip()
    if not 1 <= len(text) <= 400:
        raise ValueError(f"entry must be 1-400 chars, got {len(text)}")
    # The judge's brief requires a committed price path AND an exact
    # invalidation level: both must appear as concrete dollar prices.
    prices = re.findall(r"\$[\d,]+(?:\.\d+)?", text)
    if len(prices) < 2:
        raise ValueError(f"call needs a target and an invalidation price, found {prices}")
    if text.count(".") > 2:
        raise ValueError("call must be one or two sentences")
    return text


def write_entry(text: str) -> str:
    """Write to /output/entry.txt; fall back to a local output dir."""
    for path in (OUTPUT_PATH, LOCAL_FALLBACK):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        except OSError:
            continue
    raise OSError("no writable output path")


def main() -> None:
    text = build_call()
    path = write_entry(text)
    print(f"Wrote {len(text)} chars to {path}")
    print(text)


if __name__ == "__main__":
    main()
