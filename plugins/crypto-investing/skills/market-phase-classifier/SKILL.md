---
name: market-phase-classifier
description: Use when the user asks whether crypto is in a bull market, bear market, accumulation phase, distribution phase, risk-on regime, risk-off regime, market phase, market regime, or asks for a crypto market phase score. Do not use for buy/sell recommendations or trade execution.
---

# Market Phase Classifier

## Setup

Before analysis, load `../../shared/source-discipline.md` and `../../shared/source-pack-framework.md`. Use user-supplied data first. If the user asks for a current classification and required data is missing, gather current public/provider sources when available and timestamp every material metric. Never fabricate live market data.

## Purpose

Classify crypto market regime using a simple data-backed model across BTC market structure, liquidity, breadth, and leverage/sentiment quality. This workflow gives regime posture, not transaction advice.

## Required Output Header

Start every final answer with exactly this shape:

```text
Phase: bear_market / bear_rally / neutral_transition / early_bull / bull_market
Score: -100 to +100
Confidence: high / medium / low / insufficient
As of: timestamp
```

Then include `Decision posture`, a bucket score table, evidence freshness, missing metrics, and what would change the classification. Do not say `buy`, `sell`, `accumulate`, `add`, or `exit` as an instruction.

## Required Metrics

Try to gather or request:

- BTC price, 200D MA, 200W MA, 20D trend, and 50D trend.
- BTC prior swing high/low and weekly close level.
- BTC/ETH ETF 5d and 4w net flows.
- Stablecoin supply 7d, 30d, and 90d change.
- BTC funding rate and open interest change.
- ETH/BTC ratio.
- Top 100 breadth above 20D and 50D moving averages.
- Total crypto market cap trend.
- BTC dominance trend.
- Optional: DeFi TVL, DEX volume, protocol fees.

## Scoring Model

Use four buckets:

- BTC market structure: 30%.
- Liquidity: 30%.
- Breadth: 25%.
- Leverage/sentiment quality: 15%.

For supplied CSV/JSON data, run:

```bash
python3 scripts/market_phase_classifier.py market_phase.json --output-dir output
```

The script is deterministic over supplied indicators. It does not fetch live data.

## Phase Bands

- `+60 to +100`: `bull_market`
- `+20 to +59`: `early_bull`
- `-19 to +19`: `neutral_transition`
- `-20 to -59`: `bear_rally`
- `-60 to -100`: `bear_market`

Use `bear_rally` for the negative mid-band in script-backed output. In prose, describe it as risk-off when evidence supports that framing.

## Decision Posture Language

Use language like:

- `Decision posture: risk-on confirmation improving, but not implementation-ready.`
- `Decision posture: bear market remains active; rallies are unconfirmed.`
- `Decision posture: transition regime; wait for liquidity and breadth confirmation.`

Avoid personalized financial advice, trade execution, tax, legal, custody, wallet, or exchange instructions.

