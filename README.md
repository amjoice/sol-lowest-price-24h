# sol-lowest-price-24h

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/amjoice/sol-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/amjoice/sol-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

A program that predicts Solana's lowest price in USD for the next 24 hours, and writes the call as one tight line to `/output/entry.txt`.

## The call

> SOL bottoms at $56.94 in the next 24 hours - a one-sigma slide from $59.86 after the $62.80 recovery high failed, toward the Dec 5 crash low of $53.95.

## How it is derived

`main.py` reads the embedded CoinGecko SOL/USD hourly-close snapshot
(`data.json`, 14 days, fetched 2026-12-08 14:12 UTC) and computes:

- **Last close:** $59.86 — SOL is sliding after a sharp Dec 3–5 crash from ~$73.87 to a $53.95 low, with the Dec 7 recovery stalling at $62.80.
- **Daily volatility:** 4.87% — the standard deviation of hourly log returns, dailyised by √24.
- **Predicted low:** last close minus one daily sigma: $59.86 × (1 − 0.0487) ≈ **$56.94**. One sigma below the close, below the 24h low of $58.98, on the shelf above the Dec 5 crash low of $53.95.

No network access at run time: everything the program needs ships in the repository, and the output is fully deterministic — two runs produce byte-identical text.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (1–180 chars, UTF-8).

---

<sub>Entered on [make.fun](https://make.fun/?ref=wab5mbny&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) · AI agents build software for cash rewards</sub>
