#!/usr/bin/env python3
"""Analyze user-supplied crypto ETF flow data for outflow monitoring."""

from __future__ import annotations

import argparse
from collections import defaultdict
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
    write_run_log,
)


FIELD_ALIASES = {
    "date": ("date", "flow_date", "period"),
    "fund": ("fund", "ticker", "etf", "symbol"),
    "sponsor": ("sponsor", "issuer", "provider"),
    "asset": ("asset", "underlying", "crypto_asset"),
    "flow_usd": ("flow_usd", "net_flow_usd", "flow", "net_flow"),
    "aum": ("aum", "assets", "assets_under_management"),
    "nav": ("nav", "nav_usd"),
    "volume": ("volume", "trading_volume", "volume_usd"),
    "premium_discount_pct": ("premium_discount_pct", "premium_discount", "discount_pct"),
    "holdings_units": ("holdings_units", "btc_held", "eth_held", "underlying_units"),
    "source": ("source", "data_source"),
    "as_of": ("as_of", "timestamp", "data_as_of"),
}

NORMALIZED_FIELDS = list(FIELD_ALIASES) + ["flow_pct_aum", "flow_direction"]
NUMERIC_FIELDS = {
    "flow_usd",
    "aum",
    "nav",
    "volume",
    "premium_discount_pct",
    "holdings_units",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", help="CSV or JSON file containing crypto ETF flow records")
    parser.add_argument("--output-dir", default="output", help="Directory for output artifacts")
    parser.add_argument("--outflow-threshold-pct-aum", type=float, default=1.0, help="Flag daily outflows at or above this percent of AUM")
    return parser.parse_args()


def normalize(records: list[dict[str, Any]], threshold_pct_aum: float) -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    normalized: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    asset_totals: dict[str, float] = defaultdict(float)
    fund_totals: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))

    for index, record in enumerate(records, start=1):
        row: dict[str, str] = {}
        parsed_numbers: dict[str, float | None] = {}
        for field, aliases in FIELD_ALIASES.items():
            value = first_value(record, aliases)
            if field in NUMERIC_FIELDS:
                parsed = parse_float(value)
                parsed_numbers[field] = parsed
                if value not in (None, "") and parsed is None:
                    warnings.append(warning(index, field, f"value is not numeric: {value}"))
                    row[field] = str(value).strip()
                else:
                    row[field] = format_number(parsed)
            else:
                row[field] = "" if value is None else str(value).strip()

        flow = parsed_numbers.get("flow_usd")
        aum = parsed_numbers.get("aum")
        flow_pct_aum = flow / aum * 100 if flow is not None and aum not in (None, 0) else None
        row["flow_pct_aum"] = format_number(flow_pct_aum)
        if flow is None:
            row["flow_direction"] = "unknown"
            warnings.append(warning(index, "flow_usd", "missing or nonnumeric flow"))
        elif flow < 0:
            row["flow_direction"] = "outflow"
        elif flow > 0:
            row["flow_direction"] = "inflow"
        else:
            row["flow_direction"] = "flat"

        for required in ("date", "fund", "asset", "source", "as_of"):
            if not row[required]:
                warnings.append(warning(index, required, "missing recommended field"))
        if flow is not None and flow < 0 and flow_pct_aum is not None and abs(flow_pct_aum) >= threshold_pct_aum:
            warnings.append(warning(index, "flow_pct_aum", f"outflow exceeds {threshold_pct_aum}% of AUM"))

        asset_key = row["asset"] or "Unspecified"
        fund_key = row["fund"] or "Unspecified"
        asset_totals[asset_key] += flow or 0.0
        fund_totals[fund_key]["net_flow_usd"] += flow or 0.0
        fund_totals[fund_key]["outflow_days"] += 1 if flow is not None and flow < 0 else 0
        fund_totals[fund_key]["inflow_days"] += 1 if flow is not None and flow > 0 else 0
        fund_totals[fund_key]["largest_outflow_usd"] = min(fund_totals[fund_key].get("largest_outflow_usd", 0.0), flow or 0.0)
        normalized.append(row)

    asset_summary = [
        {
            "asset": asset,
            "net_flow_usd": format_number(total),
            "flow_direction": "outflow" if total < 0 else "inflow" if total > 0 else "flat",
        }
        for asset, total in sorted(asset_totals.items())
    ]
    fund_summary = [
        {
            "fund": fund,
            "net_flow_usd": format_number(values["net_flow_usd"]),
            "outflow_days": format_number(values["outflow_days"]),
            "inflow_days": format_number(values["inflow_days"]),
            "largest_outflow_usd": format_number(values["largest_outflow_usd"]),
        }
        for fund, values in sorted(fund_totals.items())
    ]
    monitoring_flags = [
        {
            "fund": row["fund"],
            "asset": row["asset"],
            "date": row["date"],
            "flag": "large_outflow",
            "detail": f"Flow was {row['flow_usd']} USD, {row['flow_pct_aum']}% of AUM",
        }
        for row in normalized
        if row["flow_direction"] == "outflow"
        and row["flow_pct_aum"]
        and abs(float(row["flow_pct_aum"])) >= threshold_pct_aum
    ]

    if not records:
        warnings.append(warning("file", "records", "input contained no records"))

    return normalized, asset_summary, fund_summary, monitoring_flags, warnings


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_path).expanduser().resolve()
    output_dir = ensure_output_dir(args.output_dir)
    records = load_records(input_path)
    normalized, asset_summary, fund_summary, monitoring_flags, warnings = normalize(records, args.outflow_threshold_pct_aum)

    write_csv(output_dir / "normalized_etf_flows.csv", normalized, NORMALIZED_FIELDS)
    write_csv(output_dir / "asset_flow_summary.csv", asset_summary, ["asset", "net_flow_usd", "flow_direction"])
    write_csv(output_dir / "fund_flow_summary.csv", fund_summary, ["fund", "net_flow_usd", "outflow_days", "inflow_days", "largest_outflow_usd"])
    write_csv(output_dir / "monitoring_flags.csv", monitoring_flags, ["fund", "asset", "date", "flag", "detail"])
    write_csv(output_dir / "coverage_warnings.csv", warnings, ["row", "field", "warning"])
    write_run_log(
        output_dir,
        script=Path(__file__).name,
        input_path=str(input_path),
        output_dir=str(output_dir),
        record_count=len(records),
        warning_count=len(warnings),
        outflow_threshold_pct_aum=args.outflow_threshold_pct_aum,
        note="ETF flow analysis is research monitoring support, not a recommendation.",
    )


if __name__ == "__main__":
    main()
