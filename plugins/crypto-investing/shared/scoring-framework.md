# Crypto Investing Scoring Framework

Scores are research-priority triage, not investment recommendations.

## Default Weights

- `liquidity`: 20
- `traction`: 20
- `tokenomics_overhang`: 15
- `valuation`: 15
- `catalyst_strength`: 10
- `protocol_risk`: 10
- `data_quality`: 10

Each score should be on a 0-100 scale before weighting. Higher is better. For risk or overhang categories, higher means lower risk or less overhang. Missing fields reduce data-quality and should generate warnings rather than fabricated values.

## Interpretation

- `80-100`: high-priority diligence candidate.
- `65-79`: promising watchlist or follow-up candidate.
- `50-64`: screen flag only; needs evidence or better setup.
- `<50`: deprioritized or reject unless the user has a specific reason to continue.

## Required Output Posture

Every scored output must include the weight set, source posture, missing data, warnings, and a statement that scoring is a triage aid. Do not equate score rank with buy/sell/hold advice.

