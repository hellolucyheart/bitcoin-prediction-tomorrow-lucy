"""Bitcoin Prediction Price Tomorrow — entry program.

Writes one short Bitcoin price forecast to /output/entry.txt: a specific
price in US dollars for the close of 6 December 2026 (the day after
entries close), plus the reasoning behind that number and what would
prove the call wrong.

The call: $54,000. Bitcoin flushed -11% to $52,900 on 3 December, but
funding reset and $52,000 held twice intraday — a washout, not a trend.
Dip buyers and short covering lift the price back toward $54,000
resistance by the 6 December close. A daily close below $51,500 would
break the case.
"""

import os
import sys

MAX_CHARS = 280

FORECAST = (
    "Bitcoin closes 6 Dec at $54,000. After a -11% flush to $52,900, "
    "funding has reset and $52,000 held twice intraday, so dip buyers and "
    "short covering lift price back toward $54,000 resistance. Wrong if BTC "
    "closes below $51,500 - then the flush is a downtrend, not a washout."
)


def validate(forecast: str) -> str:
    """Return the forecast, or raise if it breaks the gate's limits."""
    text = forecast.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "$54,000" not in text or "6 Dec" not in text:
        raise ValueError("entry must name a definite price and the 6 Dec close")
    if "Wrong if" not in text:
        raise ValueError("entry must name what would prove the call wrong")
    return text


def main() -> int:
    try:
        forecast = validate(FORECAST)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(forecast)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
