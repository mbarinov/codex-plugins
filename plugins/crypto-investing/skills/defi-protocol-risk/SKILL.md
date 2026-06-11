---
name: defi-protocol-risk
description: Use for DeFi protocol risk diligence covering smart contracts, bridges, oracles, liquidations, governance, counterparty, incentive, and composability risks. Do not use for wallet support, custody advice, or transaction execution.
---

# DeFi Protocol Risk

## Setup

Before analysis, load `../../shared/source-discipline.md` and `../../shared/source-pack-framework.md`. Prefer primary protocol docs, audit reports, risk dashboards, governance posts, incident disclosures, and user-provided files.

## Purpose

Assess protocol-specific risks that can impair token value, protocol sustainability, or portfolio exposure. This workflow supports diligence and monitoring, not execution or custody guidance.

## Workflow

1. Identify protocol category, chain(s), contracts, assets, dependencies, and user-supplied source pack.
2. Map technical and economic risks: smart contracts, admin keys, upgrades, oracle design, bridge dependence, liquidation mechanics, bad debt, counterparty concentration, collateral quality, and incentive loops.
3. Review governance and control: voting concentration, multisig, foundation or insider influence, emergency powers, treasury policy, and parameter-change process.
4. Evaluate composability and contagion: major integrations, rehypothecation, recursive leverage, liquidity dependencies, and failure paths.
5. Label evidence confidence and missing inputs. Route token-level implications to asset diligence, tokenomics, risk sizing, or memo builder.

## Output Contract

Include risk register, failure paths, dependencies, mitigants, evidence freshness, confidence, missing source requests, and investment read-through. Do not provide wallet, contract-interaction, signing, or transaction instructions.

