#!/usr/bin/env python3
"""Classify crypto market phase from supplied regime indicators."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from crypto_script_utils import (
    ensure_output_dir,
    first_value,
    format_number,
    load_records,
    parse_float,
    utc_now,
    warning,
    write_csv,
    write_json,
    write_run_log,
)


BUCKET_WEIGHTS = {
    "btc_market_structure": 30.0,
    "liquidity": 30.0,
    "breadth": 25.0,
    "leverage_sentiment_quality": 15.0,
}

FIELD_ALIASES = {
    "as_of": ("as_of", "timestamp", "data_as_of"),
    "btc_price": ("btc_price", "btc_spot", "bitcoin_price"),
    "btc_200d_ma": ("btc_200d_ma", "btc_200dma", "btc_200_day_ma"),
    "btc_200w_ma": ("btc_200w_ma", "btc_200wma", "btc_200_week_ma"),
    "btc_trend_20d": ("btc_trend_20d", "btc_20d_trend", "btc_20d_change_pct"),
    "btc_trend_50d": ("btc_trend_50d", "btc_50d_trend", "btc_50d_change_pct"),
    "btc_prior_swing_high": ("btc_prior_swing_high", "prior_swing_high"),
    "btc_prior_swing_low": ("btc_prior_swing_low", "prior_swing_low"),
    "btc_weekly_close": ("btc_weekly_close", "weekly_close"),
    "btc_etf_flow_5d": ("btc_etf_flow_5d", "btc_etf_5d_net_flow"),
    "btc_eth_etf_flow_5d": ("btc_eth_etf_flow_5d", "crypto_etf_5d_net_flow"),
    "btc_eth_etf_flow_4w": ("btc_eth_etf_flow_4w", "crypto_etf_4w_net_flow"),
    "stablecoin_supply_change_7d": ("stablecoin_supply_change_7d", "stablecoin_7d_change"),
    "stablecoin_supply_change_30d": ("stablecoin_supply_change_30d", "stablecoin_30d_change"),
    "stablecoin_supply_change_90d": ("stablecoin_supply_change_90d", "stablecoin_90d_change"),
    "btc_funding_rate_8h": ("btc_funding_rate_8h", "btc_funding", "funding_rate"),
    "btc_open_interest_change": ("btc_open_interest_change", "btc_oi_change", "open_interest_change"),
    "eth_btc_change": ("eth_btc_change", "eth_btc_trend", "ethbtc_change"),
    "top100_above_20d_ma_pct": ("top100_above_20d_ma_pct", "breadth_20d", "top100_20d_breadth"),
    "top100_above_50d_ma_pct": ("top100_above_50d_ma_pct", "breadth_50d", "top100_50d_breadth"),
    "total_crypto_market_cap_trend": ("total_crypto_market_cap_trend", "total_market_cap_trend"),
    "btc_dominance_trend": ("btc_dominance_trend", "btc_dom_trend"),
    "defi_tvl_change": ("defi_tvl_change", "defi_tvl_trend"),
    "dex_volume_change": ("dex_volume_change", "dex_volume_trend"),
    "protocol_fees_change": ("protocol_fees_change", "protocol_fees_trend"),
}

CORE_FIELDS = {
    "btc_price",
    "btc_200d_ma",
    "btc_eth_etf_flow_4w",
    "stablecoin_supply_change_30d",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", help="CSV or JSON file containing one row/object of market phase indicators")
    parser.add_argument("--output-dir", default="output", help="Directory for output artifacts")
    return parser.parse_args()


def clamp(value: float, low: float = -100.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def signed_score(condition: bool | None, positive: float, negative: float = -20.0) -> tuple[float, bool]:
    if condition is None:
        return 0.0, False
    return (positive if condition else negative), True


def value(record: dict[str, Any], field: str) -> Any:
    return first_value(record, FIELD_ALIASES[field])


def number(record: dict[str, Any], field: str) -> tuple[float | None, bool]:
    raw = value(record, field)
    parsed = parse_float(raw)
    return parsed, raw not in (None, "") and parsed is not None


def score_btc_structure(record: dict[str, Any]) -> tuple[float, float, list[str]]:
    points: list[float] = []
    available = 0
    notes: list[str] = []
    btc_price, has_price = number(record, "btc_price")
    btc_200d, has_200d = number(record, "btc_200d_ma")
    btc_200w, has_200w = number(record, "btc_200w_ma")
    trend_20d, has_20d = number(record, "btc_trend_20d")
    trend_50d, has_50d = number(record, "btc_trend_50d")
    swing_high, has_high = number(record, "btc_prior_swing_high")
    swing_low, has_low = number(record, "btc_prior_swing_low")
    weekly_close, has_weekly = number(record, "btc_weekly_close")

    score, ok = signed_score(btc_price > btc_200d if has_price and has_200d else None, 25, -30)
    points.append(score); available += int(ok)
    score, ok = signed_score(btc_price > btc_200w if has_price and has_200w else None, 15, -25)
    points.append(score); available += int(ok)
    score, ok = signed_score(trend_20d > 0 if has_20d else None, 15, -10)
    points.append(score); available += int(ok)
    score, ok = signed_score(trend_50d > 0 if has_50d else None, 15, -10)
    points.append(score); available += int(ok)
    score, ok = signed_score(weekly_close > swing_high if has_weekly and has_high else None, 20, -10)
    points.append(score); available += int(ok)
    score, ok = signed_score(weekly_close > swing_low if has_weekly and has_low else None, 10, -20)
    points.append(score); available += int(ok)

    if has_price and has_200d:
        notes.append("BTC above 200D MA" if btc_price > btc_200d else "BTC below 200D MA")
    if has_weekly and has_high and weekly_close > swing_high:
        notes.append("weekly close reclaimed prior swing high")
    if has_weekly and has_low and weekly_close <= swing_low:
        notes.append("weekly close failed prior swing low")

    coverage = available / 6
    return clamp(sum(points)), coverage, notes


def score_liquidity(record: dict[str, Any]) -> tuple[float, float, list[str]]:
    points: list[float] = []
    available = 0
    notes: list[str] = []
    stable_30d, has_stable_30d = number(record, "stablecoin_supply_change_30d")
    stable_90d, has_stable_90d = number(record, "stablecoin_supply_change_90d")
    etf_5d, has_etf_5d = number(record, "btc_eth_etf_flow_5d")
    etf_4w, has_etf_4w = number(record, "btc_eth_etf_flow_4w")
    funding, has_funding = number(record, "btc_funding_rate_8h")

    score, ok = signed_score(stable_30d >= 10_000_000_000 if has_stable_30d else None, 35, -25)
    points.append(score); available += int(ok)
    score, ok = signed_score(stable_90d > 0 if has_stable_90d else None, 15, -15)
    points.append(score); available += int(ok)
    score, ok = signed_score(etf_4w >= 3_000_000_000 if has_etf_4w else None, 30, -25)
    points.append(score); available += int(ok)
    score, ok = signed_score(etf_5d > 0 if has_etf_5d else None, 10, -10)
    points.append(score); available += int(ok)
    score, ok = signed_score(abs(funding) < 0.03 if has_funding else None, 10, -15)
    points.append(score); available += int(ok)

    if has_stable_30d:
        notes.append("stablecoin supply expanding 30D" if stable_30d > 0 else "stablecoin supply contracting 30D")
    if has_etf_4w:
        notes.append("ETF 4w flows positive" if etf_4w > 0 else "ETF 4w flows negative")

    coverage = available / 5
    return clamp(sum(points)), coverage, notes


def score_breadth(record: dict[str, Any]) -> tuple[float, float, list[str]]:
    points: list[float] = []
    available = 0
    notes: list[str] = []
    breadth_20d, has_b20 = number(record, "top100_above_20d_ma_pct")
    breadth_50d, has_b50 = number(record, "top100_above_50d_ma_pct")
    eth_btc, has_eth_btc = number(record, "eth_btc_change")
    total_mcap, has_mcap = number(record, "total_crypto_market_cap_trend")
    btc_dom, has_dom = number(record, "btc_dominance_trend")

    score, ok = signed_score(breadth_20d >= 60 if has_b20 else None, 30, -25)
    points.append(score); available += int(ok)
    score, ok = signed_score(breadth_50d >= 45 if has_b50 else None, 25, -20)
    points.append(score); available += int(ok)
    score, ok = signed_score(eth_btc > 0 if has_eth_btc else None, 20, -15)
    points.append(score); available += int(ok)
    score, ok = signed_score(total_mcap > 0 if has_mcap else None, 15, -15)
    points.append(score); available += int(ok)
    score, ok = signed_score(btc_dom <= 0 if has_dom else None, 10, -5)
    points.append(score); available += int(ok)

    if has_b20:
        notes.append(f"{format_number(breadth_20d)}% of top 100 above 20D MA")
    if has_b50:
        notes.append(f"{format_number(breadth_50d)}% of top 100 above 50D MA")

    coverage = available / 5
    return clamp(sum(points)), coverage, notes


def score_leverage_sentiment(record: dict[str, Any]) -> tuple[float, float, list[str]]:
    points: list[float] = []
    available = 0
    notes: list[str] = []
    funding, has_funding = number(record, "btc_funding_rate_8h")
    oi_change, has_oi = number(record, "btc_open_interest_change")
    stable_7d, has_stable_7d = number(record, "stablecoin_supply_change_7d")

    funding_ok = abs(funding) < 0.03 if has_funding else None
    score, ok = signed_score(funding_ok, 45, -45)
    points.append(score); available += int(ok)
    oi_ok = abs(oi_change) <= 15 if has_oi else None
    score, ok = signed_score(oi_ok, 35, -30)
    points.append(score); available += int(ok)
    score, ok = signed_score(stable_7d >= 0 if has_stable_7d else None, 20, -15)
    points.append(score); available += int(ok)

    if has_funding:
        notes.append("funding not overheated" if funding_ok else "funding is overheated or stressed")
    if has_oi:
        notes.append("OI contained" if oi_ok else "OI change is elevated")

    coverage = available / 3
    return clamp(sum(points)), coverage, notes


def phase_for_score(score: float) -> str:
    if score >= 60:
        return "bull_market"
    if score >= 20:
        return "early_bull"
    if score >= -19:
        return "neutral_transition"
    if score >= -59:
        return "bear_rally"
    return "bear_market"


def confidence(weighted_coverage: float, core_missing: bool, has_as_of: bool) -> str:
    if core_missing or weighted_coverage < 0.40:
        return "insufficient"
    if weighted_coverage >= 0.85 and has_as_of:
        return "high"
    if weighted_coverage >= 0.65:
        return "medium"
    return "low"


def classify(record: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, str]], list[dict[str, str]]]:
    bucket_functions = {
        "btc_market_structure": score_btc_structure,
        "liquidity": score_liquidity,
        "breadth": score_breadth,
        "leverage_sentiment_quality": score_leverage_sentiment,
    }
    bucket_rows: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    weighted_score = 0.0
    weighted_coverage = 0.0

    for bucket, scorer in bucket_functions.items():
        raw_score, coverage, notes = scorer(record)
        weight = BUCKET_WEIGHTS[bucket]
        contribution = raw_score * weight / 100
        weighted_score += contribution
        weighted_coverage += coverage * weight / 100
        bucket_rows.append({
            "bucket": bucket,
            "weight": format_number(weight),
            "raw_score": format_number(raw_score),
            "coverage": format_number(coverage),
            "weighted_contribution": format_number(contribution),
            "notes": "; ".join(notes),
        })

    missing = []
    for field in FIELD_ALIASES:
        raw = value(record, field)
        if field != "as_of" and raw not in (None, ""):
            parsed = parse_float(raw)
            if parsed is None and field != "as_of":
                warnings.append(warning(1, field, f"value is not numeric: {raw}"))
        if field in CORE_FIELDS and (raw in (None, "") or parse_float(raw) is None):
            missing.append(field)

    for field in CORE_FIELDS:
        raw = value(record, field)
        if raw in (None, ""):
            warnings.append(warning(1, field, "missing core field"))
        elif parse_float(raw) is None:
            warnings.append(warning(1, field, "core field is not numeric"))

    for recommended in ("top100_above_20d_ma_pct", "top100_above_50d_ma_pct", "btc_funding_rate_8h", "btc_open_interest_change", "eth_btc_change"):
        if value(record, recommended) in (None, ""):
            warnings.append(warning(1, recommended, "missing recommended field"))

    has_as_of = value(record, "as_of") not in (None, "")
    if not has_as_of:
        warnings.append(warning(1, "as_of", "missing as-of timestamp; generated output timestamp used"))
    as_of = str(value(record, "as_of") or utc_now())
    score = clamp(weighted_score)
    result = {
        "phase": phase_for_score(score),
        "score": round(score, 2),
        "confidence": confidence(weighted_coverage, bool(missing), has_as_of),
        "as_of": as_of,
        "weighted_coverage": round(weighted_coverage, 4),
        "decision_posture": decision_posture(phase_for_score(score)),
        "missing_core_fields": missing,
        "note": "Market phase classification is regime research support, not a buy/sell recommendation.",
    }
    return result, bucket_rows, warnings


def decision_posture(phase: str) -> str:
    if phase == "bull_market":
        return "risk-on regime confirmed by supplied indicators; still not implementation-ready without current source checks."
    if phase == "early_bull":
        return "risk-on confirmation improving, but not implementation-ready."
    if phase == "neutral_transition":
        return "transition regime; wait for liquidity and breadth confirmation."
    if phase == "bear_rally":
        return "risk-off or bear-rally regime; rallies are not fully confirmed."
    return "bear market remains active; rallies are unconfirmed."


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_path).expanduser().resolve()
    output_dir = ensure_output_dir(args.output_dir)
    records = load_records(input_path)
    record = records[0] if records else {}
    result, bucket_rows, warnings = classify(record)
    if not records:
        warnings.append(warning("file", "records", "input contained no records"))

    write_json(output_dir / "market_phase_score.json", result)
    write_csv(output_dir / "market_phase_score.csv", [result], ["phase", "score", "confidence", "as_of", "weighted_coverage", "decision_posture", "note"])
    write_csv(output_dir / "bucket_scores.csv", bucket_rows, ["bucket", "weight", "raw_score", "coverage", "weighted_contribution", "notes"])
    write_csv(output_dir / "coverage_warnings.csv", warnings, ["row", "field", "warning"])
    write_run_log(
        output_dir,
        script=Path(__file__).name,
        input_path=str(input_path),
        output_dir=str(output_dir),
        record_count=len(records),
        warning_count=len(warnings),
        weights=BUCKET_WEIGHTS,
        note="Market phase classification is regime research support, not a buy/sell recommendation.",
    )


if __name__ == "__main__":
    main()
