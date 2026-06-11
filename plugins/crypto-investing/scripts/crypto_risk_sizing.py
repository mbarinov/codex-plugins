#!/usr/bin/env python3
"""Calculate crypto position scenario P&L and risk-sizing support from supplied assumptions."""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


DEFAULT_SCENARIOS = [
    {"name": "upside", "price_change_pct": 0.5},
    {"name": "downside", "price_change_pct": -0.35},
    {"name": "stress", "price_change_pct": -0.65},
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", help="JSON file containing portfolio assumptions")
    parser.add_argument("--output-dir", default="output", help="Directory for output artifacts")
    return parser.parse_args()


def as_float(value: Any, default: float = 0.0) -> float:
    if value in (None, ""):
        return default
    try:
        return float(str(value).replace(",", "").replace("$", ""))
    except ValueError:
        return default


def fmt(value: float) -> str:
    return f"{value:.6f}".rstrip("0").rstrip(".")


def load_payload(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("input JSON must contain an object")
    return payload


def position_value(position: dict[str, Any]) -> float:
    explicit = as_float(position.get("current_value"), -1.0)
    if explicit >= 0:
        return explicit
    return as_float(position.get("quantity")) * as_float(position.get("price"))


def scenario_rows(payload: dict[str, Any], portfolio_value: float) -> list[dict[str, str]]:
    scenarios = payload.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        scenarios = DEFAULT_SCENARIOS
    rows: list[dict[str, str]] = []
    for position in payload.get("positions", []):
        if not isinstance(position, dict):
            continue
        asset = str(position.get("asset") or position.get("symbol") or "Unknown")
        value = position_value(position)
        for scenario in scenarios:
            if not isinstance(scenario, dict):
                continue
            change = as_float(scenario.get("price_change_pct"))
            pnl = value * change
            rows.append({
                "asset": asset,
                "scenario": str(scenario.get("name", "scenario")),
                "current_value": fmt(value),
                "price_change_pct": fmt(change),
                "pnl": fmt(pnl),
                "portfolio_pnl_pct": fmt(pnl / portfolio_value if portfolio_value else 0.0),
            })
    return rows


def position_limit_rows(payload: dict[str, Any], portfolio_value: float) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    default_loss_budget_pct = as_float(payload.get("loss_budget_pct"), 0.02)
    default_stress_pct = abs(as_float(payload.get("stress_price_change_pct"), -0.65)) or 0.65
    max_position_weight = as_float(payload.get("max_position_weight"), 0.15)

    for position in payload.get("positions", []):
        if not isinstance(position, dict):
            continue
        asset = str(position.get("asset") or position.get("symbol") or "Unknown")
        value = position_value(position)
        stress_pct = abs(as_float(position.get("stress_price_change_pct"), default_stress_pct)) or default_stress_pct
        loss_budget_pct = as_float(position.get("loss_budget_pct"), default_loss_budget_pct)
        loss_budget_usd = as_float(position.get("loss_budget_usd"), portfolio_value * loss_budget_pct)
        max_value_by_loss = loss_budget_usd / stress_pct if stress_pct else 0.0
        max_value_by_weight = portfolio_value * as_float(position.get("max_weight"), max_position_weight)
        recommended_limit = min(max_value_by_loss, max_value_by_weight)
        current_weight = value / portfolio_value if portfolio_value else 0.0
        rows.append({
            "asset": asset,
            "current_value": fmt(value),
            "current_weight": fmt(current_weight),
            "stress_price_change_pct": fmt(-stress_pct),
            "loss_budget_usd": fmt(loss_budget_usd),
            "max_value_by_loss_budget": fmt(max_value_by_loss),
            "max_value_by_weight": fmt(max_value_by_weight),
            "risk_screen_limit": fmt(recommended_limit),
            "binding_constraint": "loss_budget" if max_value_by_loss <= max_value_by_weight else "max_weight",
            "status": "over_limit" if value > recommended_limit and recommended_limit > 0 else "within_limit",
        })
    return rows


def liquidity_rows(payload: dict[str, Any]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    max_adv_participation = as_float(payload.get("max_adv_participation"), 0.1)
    for position in payload.get("positions", []):
        if not isinstance(position, dict):
            continue
        asset = str(position.get("asset") or position.get("symbol") or "Unknown")
        value = position_value(position)
        volume = as_float(position.get("volume_24h"))
        exit_capacity = volume * max_adv_participation
        exit_days = value / exit_capacity if exit_capacity else 0.0
        if not volume:
            flag = "missing_liquidity"
        elif exit_days > 5:
            flag = "slow_exit"
        elif exit_days > 2:
            flag = "watch"
        else:
            flag = "ok"
        rows.append({
            "asset": asset,
            "current_value": fmt(value),
            "volume_24h": fmt(volume),
            "max_adv_participation": fmt(max_adv_participation),
            "estimated_exit_days": fmt(exit_days),
            "liquidity_flag": flag,
        })
    return rows


def monitoring_rows(position_limits: list[dict[str, str]], liquidity: list[dict[str, str]]) -> list[dict[str, str]]:
    liquidity_by_asset = {row["asset"]: row for row in liquidity}
    rows: list[dict[str, str]] = []
    for row in position_limits:
        asset = row["asset"]
        rows.append({
            "asset": asset,
            "trigger": "risk limit breach" if row["status"] == "over_limit" else "scheduled risk refresh",
            "rule": f"Review if value exceeds risk screen limit of {row['risk_screen_limit']}",
            "severity": "high" if row["status"] == "over_limit" else "medium",
        })
        liquidity_flag = liquidity_by_asset.get(asset, {}).get("liquidity_flag", "missing_liquidity")
        if liquidity_flag != "ok":
            rows.append({
                "asset": asset,
                "trigger": "liquidity deterioration",
                "rule": f"Refresh volume and exit capacity; current flag is {liquidity_flag}",
                "severity": "high" if liquidity_flag in {"missing_liquidity", "slow_exit"} else "medium",
            })
    return rows


def write_csv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_path).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    payload = load_payload(input_path)
    portfolio_value = as_float(payload.get("portfolio_value"))
    if portfolio_value <= 0:
        portfolio_value = sum(position_value(position) for position in payload.get("positions", []) if isinstance(position, dict))

    scenarios = scenario_rows(payload, portfolio_value)
    limits = position_limit_rows(payload, portfolio_value)
    liquidity = liquidity_rows(payload)
    monitoring = monitoring_rows(limits, liquidity)

    write_csv(output_dir / "scenario_pnl.csv", scenarios, ["asset", "scenario", "current_value", "price_change_pct", "pnl", "portfolio_pnl_pct"])
    write_csv(output_dir / "position_limits.csv", limits, ["asset", "current_value", "current_weight", "stress_price_change_pct", "loss_budget_usd", "max_value_by_loss_budget", "max_value_by_weight", "risk_screen_limit", "binding_constraint", "status"])
    write_csv(output_dir / "liquidity_flags.csv", liquidity, ["asset", "current_value", "volume_24h", "max_adv_participation", "estimated_exit_days", "liquidity_flag"])
    write_csv(output_dir / "monitoring_rules.csv", monitoring, ["asset", "trigger", "rule", "severity"])

    run_log = {
        "script": Path(__file__).name,
        "input_path": str(input_path),
        "output_dir": str(output_dir),
        "portfolio_value": portfolio_value,
        "position_count": len([position for position in payload.get("positions", []) if isinstance(position, dict)]),
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    (output_dir / "run_log.json").write_text(json.dumps(run_log, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
