#!/usr/bin/env python3
"""Normalize user-supplied crypto on-chain, treasury, staking, and usage metrics."""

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
    warning,
    write_csv,
    write_run_log,
)


FIELD_ALIASES = {
    "asset": ("asset", "name", "token", "protocol"),
    "symbol": ("symbol", "ticker"),
    "chain": ("chain", "network"),
    "date": ("date", "metric_date", "period"),
    "holders": ("holders", "holder_count"),
    "active_addresses": ("active_addresses", "daily_active_addresses", "daa"),
    "transactions": ("transactions", "tx_count", "transaction_count"),
    "fees": ("fees", "protocol_fees"),
    "revenue": ("revenue", "protocol_revenue"),
    "tvl": ("tvl", "total_value_locked"),
    "dex_volume": ("dex_volume", "dex_volume_24h", "volume_dex"),
    "bridge_flows": ("bridge_flows", "net_bridge_flows", "bridge_netflow"),
    "staking_amount": ("staking_amount", "staked_tokens", "staked"),
    "staking_rate": ("staking_rate", "pct_staked", "staked_pct"),
    "treasury_value": ("treasury_value", "treasury_usd", "treasury"),
    "source": ("source", "provider"),
    "as_of": ("as_of", "timestamp", "data_as_of"),
}

OUTPUT_FIELDS = list(FIELD_ALIASES)
NUMERIC_FIELDS = {
    "holders",
    "active_addresses",
    "transactions",
    "fees",
    "revenue",
    "tvl",
    "dex_volume",
    "bridge_flows",
    "staking_amount",
    "staking_rate",
    "treasury_value",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", help="CSV or JSON file containing on-chain metric records")
    parser.add_argument("--output-dir", default="output", help="Directory for output artifacts")
    return parser.parse_args()


def normalize(records: list[dict[str, Any]]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    normalized: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    for index, record in enumerate(records, start=1):
        row: dict[str, str] = {}
        for field, aliases in FIELD_ALIASES.items():
            value = first_value(record, aliases)
            if field in NUMERIC_FIELDS:
                parsed = parse_float(value)
                if value not in (None, "") and parsed is None:
                    warnings.append(warning(index, field, f"value is not numeric: {value}"))
                    row[field] = str(value).strip()
                else:
                    row[field] = format_number(parsed)
            else:
                row[field] = "" if value is None else str(value).strip()

        for required in ("asset", "symbol", "source", "as_of"):
            if not row[required]:
                warnings.append(warning(index, required, "missing recommended field"))
        normalized.append(row)

    if not records:
        warnings.append(warning("file", "records", "input contained no records"))

    return normalized, warnings


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_path).expanduser().resolve()
    output_dir = ensure_output_dir(args.output_dir)

    records = load_records(input_path)
    normalized, warnings = normalize(records)

    write_csv(output_dir / "normalized_onchain_metrics.csv", normalized, OUTPUT_FIELDS)
    write_csv(output_dir / "coverage_warnings.csv", warnings, ["row", "field", "warning"])
    write_run_log(
        output_dir,
        script=Path(__file__).name,
        input_path=str(input_path),
        output_dir=str(output_dir),
        record_count=len(records),
        warning_count=len(warnings),
    )


if __name__ == "__main__":
    main()
