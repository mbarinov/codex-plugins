---
name: crypto-etf-flow-monitor
description: Use for monitoring crypto ETF inflows and outflows as market-structure, liquidity, and demand signals for crypto assets. Do not use for public-equity ETF issuer diligence, trade execution, or personalized financial advice.
---

# Crypto ETF Flow Monitor

## Setup

Before analysis, load `../../shared/source-discipline.md` and `../../shared/source-pack-framework.md`. Treat ETF flow data as current market-structure data: every material flow, AUM, NAV, volume, premium/discount, or holdings figure needs a provider/source and as-of date.

## Purpose

Monitor crypto ETF inflows and outflows to understand spot demand, redemption pressure, liquidity conditions, basis risk, and possible read-through to crypto-native assets. This workflow supports research and monitoring, not public-equity ETF product diligence or trade execution.

## Workflow

1. Define scope: asset class, funds, sponsors, geography, spot versus futures exposure, date range, and supplied data source.
2. Normalize daily or period flows: inflow/outflow, net flow, AUM, NAV, volume, premium/discount, holdings, shares outstanding, and source timestamp.
3. Identify outflow pressure: consecutive outflow days, largest outflow days, outflow as percent of AUM, flow reversal, sponsor concentration, and asset-level net flow.
4. Compare read-through: flow pressure versus spot price, liquidity, volatility, exchange flows, futures basis, and catalyst context when supplied or verified.
5. Classify signal strength as `high`, `medium`, `low`, or `insufficient` based on source freshness, coverage, fund breadth, and market context.
6. Route follow-up work to portfolio monitor, portfolio risk sizing, catalyst monitor, relative value analysis, or memo builder.

## Script Support

When the user supplies crypto ETF flow CSV/JSON, use:

```bash
python3 scripts/etf_flow_monitor.py etf_flows.csv --output-dir output
```

The script only processes supplied flow data. It does not fetch ETF, exchange, or market data.

## Output Contract

Include scope, source posture, asset-level net flows, fund-level flow table, outflow streaks, flow as percent of AUM, largest outflow days, monitoring flags, market read-through, and missing inputs. State clearly when supplied ETF data is stale or incomplete.

