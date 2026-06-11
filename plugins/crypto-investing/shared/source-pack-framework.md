# Crypto Investing Source Pack Framework

Use this framework for evidence control, freshness, and source labeling.

## Evidence Tiers

- `tier_1_primary`: protocol docs, governance forums, official dashboards, token contracts, audit reports, foundation posts, treasury disclosures, and user-provided source files.
- `tier_2_provider`: reputable market, exchange, on-chain, data-terminal, research, and analytics sources with clear provider attribution.
- `tier_3_public`: current web sources, news, social, forum summaries, and secondary aggregators.
- `tier_4_assumption`: user assumptions, model assumptions, estimates, or unverified figures.

## Freshness Labels

- `current`: source timestamp or access date is fit for the requested decision.
- `recent`: likely usable, but not fresh enough for implementation-ready language.
- `stale`: old enough that the conclusion could change.
- `unknown_freshness`: no reliable date or as-of time.

## Confidence Labels

- `high`: primary or provider-backed evidence, cross-checked where material.
- `medium`: source-backed but incomplete, stale, or dependent on assumptions.
- `low`: thin, indirect, social, or mostly assumption-driven.
- `insufficient`: not enough evidence to support the requested conclusion.

## Citation Posture

Name the source or provider for every material market, on-chain, tokenomics, governance, unlock, TVL, flow, revenue, fee, staking, holder, treasury, or portfolio claim. If exact citations are unavailable, label the claim as user-supplied, provider-supplied, or assumption-based.

## Stale Data Handling

When stale or missing inputs affect the decision, state what can be concluded now, what cannot be concluded, and which data must be refreshed before stronger language is appropriate.

