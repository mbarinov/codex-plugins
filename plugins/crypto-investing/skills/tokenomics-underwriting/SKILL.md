---
name: tokenomics-underwriting
description: Use for crypto token supply, unlocks, emissions, incentives, float, FDV, governance concentration, treasury, and value-accrual analysis. Do not use for generic asset diligence or personalized trade advice.
---

# Tokenomics Underwriting

## Setup

Before analysis, load `../../shared/source-discipline.md` and `../../shared/source-pack-framework.md`. Use supplied cap tables, vesting schedules, emissions files, whitepapers, governance docs, and primary token documentation before public summaries.

## Purpose

Underwrite whether token economics support or weaken an investable thesis. Treat supply, float, unlocks, emissions, insiders, staking, incentives, governance control, treasury policy, and value accrual as core evidence.

## Workflow

1. Normalize token supply: circulating supply, total supply, max supply, FDV, free float, treasury, foundation, team, investors, ecosystem incentives, staking, and burned or locked amounts.
2. Map future supply: unlock dates, cliffs, linear vesting, emissions, inflation, staking rewards, liquidity mining, grants, and treasury distributions.
3. Evaluate pressure: unlock size versus volume/liquidity, holder concentration, expected sell pressure, market-maker or exchange dependencies, and narrative or catalyst overlap.
4. Test value accrual: fee switch, buybacks, burns, staking cash flows, governance rights, collateral utility, gas demand, MEV capture, real yield, or lack of token claim.
5. Identify reflexivity: incentives that inflate usage, circular TVL, mercenary capital, protocol-owned liquidity, leverage, and points or airdrop distortions.
6. Produce an underwriting conclusion: supportive, neutral, overhang, broken, or data insufficient.

## Script Support

When the user supplies unlock schedules, use:

```bash
python3 scripts/token_unlock_analyzer.py unlocks.csv --output-dir output
```

The script only analyzes supplied schedules and assumptions. It does not fetch live unlock data.

## Output Contract

Include supply table, unlock calendar, emissions/incentive read-through, value-accrual analysis, governance/control risks, pressure points, conclusion, and open data requests.
