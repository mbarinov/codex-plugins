# Crypto Investing

Crypto-native Codex workflows for token and protocol diligence, tokenomics, catalysts, market phase classification, crypto ETF flows, DeFi risk, relative value, portfolio monitoring, risk sizing, scoring, reports, and investment memos.

## When to use this plugin

Use Crypto Investing when the request is explicitly about crypto-native investment research: tokens, protocols, ecosystems, on-chain and market metrics, tokenomics, market phase, bull/bear regime, risk-on/risk-off conditions, unlocks, governance, DeFi risk, crypto ETF flows, catalysts, relative value, scoring, portfolio monitoring, or portfolio risk. It is not a wallet-security, tax, legal, custody, exchange, transaction, or trade-execution plugin.

## Example prompts

- `@Crypto Investing Help me get started`
- `Screen these tokens and rank the strongest diligence candidates`
- `Analyze this token unlock schedule and flag the pressure points`
- `Score this token universe from my candidate CSV`
- `Classify the crypto market phase from these indicators`
- `Is crypto in a bull market or bear rally?`
- `Normalize these on-chain metrics and show coverage gaps`
- `Review what changed in this crypto portfolio since last month`
- `Monitor Bitcoin ETF outflows from this daily flow export`
- `Compare these lending protocols on relative value and risk`
- `Build an HTML diligence report from these notes and tables`
- `Build a crypto investment memo from these notes`

## Helper scripts

The scripts in `scripts/` only process user-supplied files. They do not fetch live prices, TVL, FDV, unlocks, flows, or wallet data.

```bash
python3 scripts/normalize_crypto_market_data.py input.csv --output-dir output/market
python3 scripts/token_unlock_analyzer.py unlocks.csv --output-dir output/unlocks
python3 scripts/crypto_risk_sizing.py portfolio.json --output-dir output/risk
python3 scripts/market_phase_classifier.py market_phase.json --output-dir output/market-phase
python3 scripts/etf_flow_monitor.py etf_flows.csv --output-dir output/etf-flows
python3 scripts/onchain_metrics_normalizer.py metrics.csv --output-dir output/onchain
python3 scripts/crypto_score_candidates.py candidates.csv --output-dir output/scoring
python3 scripts/render_crypto_report.py report_spec.json --output-dir output/report
```

Scores and reports are research support. They are not recommendations or instructions to transact.
