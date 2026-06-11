---
name: portfolio-monitor
description: Use for manual Crypto Investing portfolio what-changed reviews, stale data checks, unlock windows, liquidity deterioration, governance events, and thesis disconfirmers. Do not use for scheduled automations, trade execution, or personalized financial advice.
---

# Portfolio Monitor

## Setup

Before analysis, load `../../shared/source-discipline.md` and `../../shared/source-pack-framework.md`. This workflow is manual on request. Do not create recurring jobs, reminders, or automations unless the user explicitly asks for a separate automation workflow.

## Purpose

Review supplied portfolio, watchlist, thesis, or prior-monitoring files and identify what changed, what is stale, what risks moved, and what needs refreshed diligence. The workflow supports research monitoring rather than transaction instructions.

## Workflow

1. Define portfolio scope, review window, assets, supplied sources, and prior thesis or monitoring baseline.
2. Check stale inputs: prices, liquidity, TVL, revenue, fees, holders, staking, unlocks, governance, roadmap items, incidents, and source timestamps.
3. Flag changes: unlock windows, liquidity deterioration, governance proposals, exploits/incidents, regulatory developments, incentive changes, treasury moves, protocol KPI breaks, and thesis disconfirmers.
4. Classify each item as `refresh`, `watch`, `re-underwrite`, `route`, or `no action from supplied data`.
5. Route deeper work to tokenomics underwriting, DeFi risk, catalyst monitoring, portfolio risk sizing, asset diligence, or memo builder.

## Script Support

Use supplied-file helpers when relevant:

```bash
python3 scripts/onchain_metrics_normalizer.py metrics.csv --output-dir output
python3 scripts/crypto_risk_sizing.py portfolio.json --output-dir output
```

## Output Contract

Include review scope, source freshness, changed items, stale inputs, critical risks, next data refreshes, routed workstreams, and monitoring rules. Avoid buy, sell, stake, bridge, custody, or execution language.

