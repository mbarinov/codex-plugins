---
name: idea-triage
description: Use for screening and prioritizing crypto token, protocol, ecosystem, or sector candidates. Do not use for final trade recommendations, wallet actions, or personalized investment advice.
---

# Idea Triage

## Setup

Before analysis, load `../../shared/source-discipline.md`, `../../shared/source-pack-framework.md`, and `../../shared/scoring-framework.md` when ranking or scoring candidates. Use user-provided universes, watchlists, CSV/JSON exports, notes, and pasted tables first. Use current public sources only when the screen requires data the user did not provide.

## Purpose

Turn a crypto universe into a research-priority queue. A strong output explains why each candidate surfaced, what is investable or uninvestable today, what evidence is missing, and which workflow should handle deeper work.

## Workflow

1. Define the universe: assets, chains, sectors, market-cap band, liquidity, venue coverage, horizon, and excluded instruments.
2. Normalize identifiers: asset name, symbol, chain, token contract when supplied, category, market cap, FDV, volume, TVL, revenue, fees, staking, float, unlocks, and source dates.
3. Segment candidates by thesis path: protocol fundamentals, valuation reset, tokenomics improvement, ecosystem growth, catalyst, distress, relative value, or watchlist only.
4. Apply crypto-native triage: liquidity, exchange concentration, float, FDV overhang, unlock calendar, emissions, governance control, incentive durability, smart-contract and bridge risk, regulatory exposure, and on-chain traction quality.
5. Rank candidates as `A - deeper diligence`, `B - watchlist or catalyst needed`, `C - screen flag only`, or `Reject`.
6. Route follow-up work to asset diligence, tokenomics underwriting, catalyst monitoring, portfolio risk sizing, or memo building.

## Script Support

When the user supplies CSV/JSON market data, use:

```bash
python3 scripts/normalize_crypto_market_data.py input.csv --output-dir output
python3 scripts/onchain_metrics_normalizer.py metrics.csv --output-dir output
python3 scripts/crypto_score_candidates.py candidates.csv --output-dir output
```

The scripts only process supplied data. They do not fetch prices or on-chain metrics. Scores are research-priority triage, not recommendations.

## Output Contract

Include scope, source posture, candidate funnel, ranked table, top idea cards, rejected false positives, evidence gaps, and next workflow for each important candidate. Make clear that triage status is not an investment recommendation.
