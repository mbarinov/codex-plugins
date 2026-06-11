#!/usr/bin/env python3
"""Score user-supplied crypto candidates for research-priority triage."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from crypto_script_utils import (
    ensure_output_dir,
    first_value,
    format_number,
    load_records,
    parse_float,
    warning,
    write_csv,
    write_json,
    write_run_log,
)


DEFAULT_WEIGHTS = {
    "liquidity": 20.0,
    "traction": 20.0,
    "tokenomics_overhang": 15.0,
    "valuation": 15.0,
    "catalyst_strength": 10.0,
    "protocol_risk": 10.0,
    "data_quality": 10.0,
}

SCORE_ALIASES = {
    "liquidity": ("liquidity", "liquidity_score"),
    "traction": ("traction", "traction_score", "usage_score"),
    "tokenomics_overhang": ("tokenomics_overhang", "tokenomics_score", "overhang_score"),
    "valuation": ("valuation", "valuation_score"),
    "catalyst_strength": ("catalyst_strength", "catalyst_score"),
    "protocol_risk": ("protocol_risk", "protocol_risk_score", "risk_score"),
    "data_quality": ("data_quality", "data_quality_score"),
}

IDENTITY_ALIASES = {
    "asset": ("asset", "name", "token", "protocol"),
    "symbol": ("symbol", "ticker"),
    "category": ("category", "sector", "theme"),
    "source": ("source", "provider"),
    "as_of": ("as_of", "timestamp", "data_as_of"),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", help="CSV or JSON file containing candidate rows")
    parser.add_argument("--output-dir", default="output", help="Directory for output artifacts")
    parser.add_argument("--weights-json", help="Optional JSON object overriding default weights")
    return parser.parse_args()


def load_weights(raw_weights: str | None) -> dict[str, float]:
    weights = dict(DEFAULT_WEIGHTS)
    if raw_weights:
        overrides = json.loads(raw_weights)
        if not isinstance(overrides, dict):
            raise ValueError("--weights-json must be a JSON object")
        for key, value in overrides.items():
            if key not in weights:
                raise ValueError(f"unknown weight: {key}")
            parsed = parse_float(value)
            if parsed is None or parsed < 0:
                raise ValueError(f"weight for {key} must be non-negative")
            weights[key] = parsed
    total = sum(weights.values())
    if total <= 0:
        raise ValueError("total weight must be greater than zero")
    return weights


def bucket(score: float) -> str:
    if score >= 80:
        return "A - high-priority diligence"
    if score >= 65:
        return "B - promising watchlist"
    if score >= 50:
        return "C - screen flag only"
    return "Reject or deprioritize"


def normalize_score(value: Any, *, inverse: bool = False) -> tuple[float | None, str | None]:
    parsed = parse_float(value)
    if parsed is None:
        return None, "missing_or_not_numeric"
    bounded = max(0.0, min(100.0, parsed))
    if inverse:
        bounded = 100.0 - bounded
    return bounded, None


def score_records(records: list[dict[str, Any]], weights: dict[str, float]) -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]], list[dict[str, Any]]]:
    ranked: list[dict[str, str]] = []
    breakdown: list[dict[str, str]] = []
    breakdown_json: list[dict[str, Any]] = []
    warnings: list[dict[str, str]] = []
    weight_total = sum(weights.values())

    for index, record in enumerate(records, start=1):
        identity = {field: str(first_value(record, aliases)).strip() for field, aliases in IDENTITY_ALIASES.items()}
        asset = identity["asset"] or f"candidate_{index}"
        weighted_total = 0.0
        available_weight = 0.0
        component_scores: dict[str, float | None] = {}
        component_contributions: dict[str, float] = {}

        for component, aliases in SCORE_ALIASES.items():
            inverse = component in {"tokenomics_overhang", "protocol_risk"}
            value = first_value(record, aliases)
            score, score_warning = normalize_score(value, inverse=inverse)
            component_scores[component] = score
            if score_warning:
                warnings.append(warning(index, component, "score missing or not numeric"))
                continue
            weight = weights[component]
            available_weight += weight
            contribution = score * weight / weight_total
            component_contributions[component] = contribution
            weighted_total += contribution

        data_quality = component_scores.get("data_quality")
        if data_quality is None:
            missing_components = sum(1 for value in component_scores.values() if value is None)
            data_quality = max(0.0, 100.0 - missing_components * 12.5)
            component_scores["data_quality"] = data_quality
            weight = weights["data_quality"]
            available_weight += weight
            contribution = data_quality * weight / weight_total
            component_contributions["data_quality"] = contribution
            weighted_total += contribution

        coverage_ratio = available_weight / weight_total if weight_total else 0.0
        if coverage_ratio < 0.7:
            warnings.append(warning(index, "coverage", "less than 70% of weighted score fields supplied"))

        row = {
            "rank": "",
            "asset": asset,
            "symbol": identity["symbol"],
            "category": identity["category"],
            "research_priority_score": format_number(weighted_total),
            "bucket": bucket(weighted_total),
            "coverage_ratio": format_number(coverage_ratio),
            "source": identity["source"],
            "as_of": identity["as_of"],
            "note": "research triage only; not an investment recommendation",
        }
        ranked.append(row)

        for component in DEFAULT_WEIGHTS:
            breakdown.append({
                "asset": asset,
                "component": component,
                "raw_score": format_number(component_scores.get(component)),
                "weight": format_number(weights[component]),
                "weighted_contribution": format_number(component_contributions.get(component, 0.0)),
            })

        breakdown_json.append({
            "asset": asset,
            "identity": identity,
            "score": weighted_total,
            "bucket": row["bucket"],
            "coverage_ratio": coverage_ratio,
            "components": component_scores,
            "weights": weights,
        })

        for required in ("asset", "symbol", "source", "as_of"):
            if not identity[required]:
                warnings.append(warning(index, required, "missing recommended field"))

    ranked.sort(key=lambda row: float(row["research_priority_score"] or 0), reverse=True)
    for rank, row in enumerate(ranked, start=1):
        row["rank"] = str(rank)

    if not records:
        warnings.append(warning("file", "records", "input contained no records"))

    return ranked, breakdown, warnings, breakdown_json


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_path).expanduser().resolve()
    output_dir = ensure_output_dir(args.output_dir)
    weights = load_weights(args.weights_json)
    records = load_records(input_path)

    ranked, breakdown, warnings, breakdown_json = score_records(records, weights)
    write_csv(output_dir / "ranked_candidates.csv", ranked, ["rank", "asset", "symbol", "category", "research_priority_score", "bucket", "coverage_ratio", "source", "as_of", "note"])
    write_csv(output_dir / "scoring_breakdown.csv", breakdown, ["asset", "component", "raw_score", "weight", "weighted_contribution"])
    write_csv(output_dir / "coverage_warnings.csv", warnings, ["row", "field", "warning"])
    write_json(output_dir / "scoring_breakdown.json", breakdown_json)
    write_run_log(
        output_dir,
        script=Path(__file__).name,
        input_path=str(input_path),
        output_dir=str(output_dir),
        record_count=len(records),
        warning_count=len(warnings),
        weights=weights,
        note="Scores are research-priority triage, not recommendations.",
    )


if __name__ == "__main__":
    main()
