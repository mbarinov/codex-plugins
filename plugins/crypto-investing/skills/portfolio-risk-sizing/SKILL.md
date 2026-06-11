---
name: portfolio-risk-sizing
description: Use for crypto scenario P&L, position sizing, liquidity, concentration, drawdown, token-specific risk, and monitoring rules. Do not use for trade execution or personalized financial advice.
---

# Portfolio Risk Sizing

## Setup

Before analysis, load `../../shared/source-discipline.md` and `../../shared/source-pack-framework.md`. Use supplied portfolio files, watchlists, position data, scenario assumptions, liquidity data, and risk limits first.

## Purpose

Turn a crypto thesis or portfolio into an explicit risk posture: position size, downside exposure, liquidity constraints, concentration, retained risk, and monitoring or exit-review triggers. This is research support, not an instruction to transact.

## Workflow

1. Define asset, direction, current or proposed exposure, portfolio value, horizon, thesis exposure to retain, unwanted risks, and loss budget.
2. Normalize position data: market value, quantity, price, weight, liquidity, venue concentration, token unlocks, staking/lockup status, leverage, borrow or perp funding when supplied, and custody or operational constraints when relevant.
3. Build scenarios: upside, base, downside, stress, liquidity shock, unlock pressure, bridge/oracle incident, governance failure, regulatory shock, and market beta drawdown.
4. Size from the tightest credible constraint: loss budget, liquidity exit, concentration, volatility, drawdown tolerance, unlock overhang, smart-contract risk, and portfolio correlation.
5. State readiness gaps. Current price, liquidity, lockup, and source timestamps are required before using implementation-ready language.
6. Create monitoring rules: re-underwrite, reduce-risk review, stale-data refresh, unlock check, liquidity deterioration, governance change, exploit/incident, and thesis disconfirmation.

## Script Support

When the user supplies JSON assumptions, use:

```bash
python3 scripts/crypto_risk_sizing.py portfolio.json --output-dir output
```

The script only calculates from supplied assumptions. It does not fetch prices or portfolio balances.

## Output Contract

Include decision status, scenario P&L, binding constraint, position limits, liquidity flags, concentration, retained risks, rejected alternatives where material, monitoring rules, source posture, and missing inputs.
