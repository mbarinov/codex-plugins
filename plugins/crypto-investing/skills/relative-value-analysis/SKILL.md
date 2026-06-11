---
name: relative-value-analysis
description: Use for crypto-native relative value comparisons across token or protocol baskets such as L1s, DEXs, lending, staking, perps, infra, RWA, DePIN, or AI-token categories. Do not use for final trade execution or public-equity comps.
---

# Relative Value Analysis

## Setup

Before analysis, load `../../shared/source-discipline.md`, `../../shared/source-pack-framework.md`, and `../../shared/scoring-framework.md` when scoring candidates. Use supplied category, peer, market, tokenomics, on-chain, and valuation data first.

## Purpose

Compare crypto assets or protocols within a category to identify research-priority longs, shorts, pairs, watchlist candidates, and false positives. This is a diligence and triage workflow, not a trade recommendation engine.

## Workflow

1. Define the peer set, category, horizon, benchmark, and excluded instruments.
2. Normalize market, tokenomics, traction, liquidity, and risk data.
3. Compare valuation and fundamentals: market cap, FDV, revenue, fees, TVL quality, volume, usage, holders, retention, emissions, float, unlocks, treasury, and value accrual.
4. Compare risk: smart-contract, bridge, oracle, governance, exchange liquidity, regulatory, incentive, and narrative crowding risk.
5. Rank candidates using supplied evidence and the scoring framework when structured data exists.
6. Route top issues to asset diligence, tokenomics underwriting, DeFi risk, portfolio risk sizing, or memo builder.

## Script Support

```bash
python3 scripts/normalize_crypto_market_data.py market.csv --output-dir output
python3 scripts/onchain_metrics_normalizer.py metrics.csv --output-dir output
python3 scripts/crypto_score_candidates.py candidates.csv --output-dir output
```

## Output Contract

Include category scope, peer table, valuation and traction comparison, tokenomics and risk comparison, ranked research queue, rejected false positives, and next workstreams. State source freshness and data gaps.

