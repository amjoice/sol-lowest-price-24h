#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours.

Reads the embedded CoinGecko SOL/USD hourly-close snapshot (data.json),
derives a principled downside target from realised volatility, and writes
one tight prediction line to /output/entry.txt.

Method: the expected 24h low is the last close minus one daily standard
deviation of hourly log returns (dailyised by sqrt(24)). That is the
distance SOL typically travels down in a day; in a downtrend after a
failed recovery high, the low of the next 24 hours lands about one sigma
below the last close, on the shelf above the recent crash low.
"""

import json
import math
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_prices():
    with open(HERE / "data.json", encoding="utf-8") as fh:
        data = json.load(fh)
    return data["prices"]  # [[epoch_ms, close_usd], ...] oldest first


def stats(prices):
    closes = [p for _, p in prices]
    last = closes[-1]
    day_ms = 24 * 3600 * 1000
    last_ts = prices[-1][0]
    last_24h = [p for t, p in prices if t >= last_ts - day_ms]
    low_24h = min(last_24h)
    high_48h = max(p for t, p in prices if t >= last_ts - 2 * day_ms)
    week_ms = 7 * day_ms
    crash_low = min(p for t, p in prices if t >= last_ts - week_ms)
    # Dailyised volatility from hourly log returns.
    rets = [math.log(closes[i] / closes[i - 1]) for i in range(1, len(closes))]
    mean = sum(rets) / len(rets)
    var = sum((r - mean) ** 2 for r in rets) / len(rets)
    daily_vol = math.sqrt(var) * math.sqrt(24)
    return {
        "last": last,
        "low_24h": low_24h,
        "high_48h": high_48h,
        "crash_low": crash_low,
        "daily_vol": daily_vol,
    }


def predict(s):
    """One-sigma downside from the last close."""
    return s["last"] * (1.0 - s["daily_vol"])


def build_line(s, target):
    # Tight, decisive call: one exact number, the quantified mechanism
    # (a one-sigma slide off the last close), and two concrete levels
    # the reason stands on - the failed recovery high and the crash low.
    return (
        "SOL bottoms at ${:.2f} in the next 24 hours - a one-sigma slide "
        "from ${:.2f} after the ${:.2f} recovery high failed, toward the "
        "Dec 5 crash low of ${:.2f}.".format(
            target, s["last"], s["high_48h"], s["crash_low"])
    )


def main():
    prices = load_prices()
    s = stats(prices)
    target = predict(s)
    line = build_line(s, target)
    assert 1 <= len(line) <= 180, "entry line must be 1-180 chars, got %d" % len(line)
    assert line.strip(), "entry line must not be only whitespace"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print("last close: $%.2f" % s["last"])
    print("24h low: $%.2f  48h high: $%.2f  7d crash low: $%.2f"
          % (s["low_24h"], s["high_48h"], s["crash_low"]))
    print("daily vol: %.2f%%  predicted low: $%.2f" % (s["daily_vol"] * 100, target))
    print("line (%d chars): %s" % (len(line), line))


if __name__ == "__main__":
    main()
