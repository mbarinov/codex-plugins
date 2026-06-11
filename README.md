# mbarinov Codex Plugins

A personal Codex plugin marketplace with practical workflows for research, analysis, and repeatable diligence.

The first plugin in this marketplace is **Crypto Investing**: a crypto-native research toolkit for tokens, protocols, market regimes, ETF flows, tokenomics, DeFi risk, scoring, monitoring, reports, and investment memos.

## Quick Start

Add this marketplace to Codex:

```bash
codex plugin marketplace add mbarinov/codex-plugins --ref main
```

Install the Crypto Investing plugin:

```bash
codex plugin add crypto-investing@mbarinov-codex-plugins
```

After installing, start a new Codex thread so the new plugin skills are picked up cleanly.

## Available Plugins

### Crypto Investing

Use this plugin when you want crypto-native investment research support, including:

- market phase classification: bull market, bear market, bear rally, early bull, or neutral transition
- ETF inflow and outflow monitoring for BTC/ETH spot ETF flow data
- token and protocol diligence
- tokenomics, unlocks, emissions, float, FDV, and value accrual
- DeFi protocol risk across smart contracts, bridges, oracles, governance, liquidations, and incentives
- relative value comparisons across sectors such as L1s, DEXs, lending, staking, perps, infra, RWA, DePIN, and AI tokens
- candidate scoring from supplied CSV/JSON data
- portfolio monitoring and risk sizing
- HTML diligence reports and IC-style crypto memos

It does **not** provide personalized financial advice, buy/sell instructions, trade execution, tax advice, legal advice, custody advice, wallet security guidance, or exchange support.

## Real-World Examples

Classify the current crypto market phase:

```text
@Crypto Investing Is crypto in a bull market, bear rally, or neutral transition? Use the latest BTC trend, ETF flows, stablecoin supply, breadth, and funding data. Give me the phase score and decision posture.
```

Monitor ETF outflows:

```text
@Crypto Investing Review this BTC and ETH spot ETF flow export. Flag outflow pressure, largest redemption days, flow as a percentage of AUM, and what it implies for crypto liquidity.
```

Screen a token universe:

```text
@Crypto Investing Score this CSV of DeFi tokens. Rank research-priority candidates using liquidity, traction, valuation, tokenomics overhang, catalyst strength, protocol risk, and data quality.
```

Analyze token unlock risk:

```text
@Crypto Investing Analyze this unlock schedule for the next 90 days. Show the largest unlocks, unlocks as a percentage of supply and volume, likely pressure points, and missing data.
```

Review DeFi protocol risk:

```text
@Crypto Investing Diligence this lending protocol. Focus on oracle design, liquidation mechanics, bad debt risk, governance controls, bridge dependencies, incentives, and contagion paths.
```

Compare protocols on relative value:

```text
@Crypto Investing Compare these perp DEX tokens. Use supplied TVL, revenue, fees, volume, FDV, token incentives, unlocks, and protocol risk to identify which names deserve deeper work.
```

Monitor a portfolio:

```text
@Crypto Investing Review what changed in this crypto portfolio since last month. Flag stale inputs, ETF flow changes, liquidity deterioration, unlock windows, governance events, and thesis disconfirmers.
```

Build a memo:

```text
@Crypto Investing Turn these notes, tokenomics tables, and market data into a crypto investment committee memo. Label source freshness and clearly separate thesis posture from execution advice.
```

## Working With Data

The bundled helper scripts only process data you provide. They do not fetch live prices, TVL, flows, unlocks, wallet balances, or on-chain metrics by themselves.

Example script usage inside the plugin directory:

```bash
python3 scripts/market_phase_classifier.py market_phase.json --output-dir output/market-phase
python3 scripts/etf_flow_monitor.py etf_flows.csv --output-dir output/etf-flows
python3 scripts/token_unlock_analyzer.py unlocks.csv --output-dir output/unlocks
python3 scripts/crypto_score_candidates.py candidates.csv --output-dir output/scoring
python3 scripts/render_crypto_report.py report_spec.json --output-dir output/report
```

For current market work, the plugin should timestamp every material metric and name the source or provider. If data is missing or stale, it should lower confidence and say exactly what needs to be refreshed.

## Repository Layout

```text
.agents/plugins/marketplace.json
plugins/crypto-investing/
```

The marketplace name is:

```text
mbarinov-codex-plugins
```
