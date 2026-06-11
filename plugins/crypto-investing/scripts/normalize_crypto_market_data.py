#!/usr/bin/env python3
"""Normalize user-supplied crypto market and protocol metrics."""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


FIELD_ALIASES = {
    "asset": ("asset", "name", "token", "protocol"),
    "symbol": ("symbol", "ticker"),
    "date": ("date", "metric_date", "period"),
    "price": ("price", "price_usd", "token_price"),
    "market_cap": ("market_cap", "marketcap", "mcap"),
    "fdv": ("fdv", "fully_diluted_valuation", "fully_diluted_value"),
    "volume_24h": ("volume_24h", "volume", "daily_volume"),
    "tvl": ("tvl", "total_value_locked"),
    "fees": ("fees", "fees_annualized", "protocol_fees"),
    "revenue": ("revenue", "protocol_revenue"),
    "source": ("source", "provider"),
    "as_of": ("as_of", "timestamp", "data_as_of"),
}

OUTPUT_FIELDS = list(FIELD_ALIASES)
NUMERIC_FIELDS = {"price", "market_cap", "fdv", "volume_24h", "tvl", "fees", "revenue"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", help="CSV or JSON file containing market/protocol records")
    parser.add_argument("--output-dir", default="output", help="Directory for output artifacts")
    return parser.parse_args()


def load_records(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8") as handle:
            return [dict(row) for row in csv.DictReader(handle)]
    if path.suffix.lower() == ".json":
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, list):
            return [record for record in payload if isinstance(record, dict)]
        if isinstance(payload, dict):
            records = payload.get("records", payload.get("data"))
            if isinstance(records, list):
                return [record for record in records if isinstance(record, dict)]
            return [payload]
    raise ValueError("input_path must be a CSV or JSON file")


def first_value(record: dict[str, Any], aliases: tuple[str, ...]) -> Any:
    lowered = {str(key).strip().lower(): value for key, value in record.items()}
    for alias in aliases:
        if alias in lowered and lowered[alias] not in (None, ""):
            return lowered[alias]
    return ""


def parse_number(value: Any) -> tuple[str, str | None]:
    if value in (None, ""):
        return "", None
    text = str(value).strip().replace(",", "").replace("$", "")
    if text.endswith("%"):
        text = text[:-1]
    try:
        return f"{float(text):.6f}".rstrip("0").rstrip("."), None
    except ValueError:
        return str(value).strip(), "not_numeric"


def normalize(records: list[dict[str, Any]]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    normalized: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    for index, record in enumerate(records, start=1):
        row: dict[str, str] = {}
        for field, aliases in FIELD_ALIASES.items():
            value = first_value(record, aliases)
            if field in NUMERIC_FIELDS:
                parsed, warning = parse_number(value)
                row[field] = parsed
                if warning:
                    warnings.append({
                        "row": str(index),
                        "field": field,
                        "warning": f"value is not numeric: {value}",
                    })
            else:
                row[field] = "" if value is None else str(value).strip()

        for required in ("asset", "symbol", "source", "as_of"):
            if not row[required]:
                warnings.append({
                    "row": str(index),
                    "field": required,
                    "warning": "missing recommended field",
                })
        normalized.append(row)

    return normalized, warnings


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

    records = load_records(input_path)
    normalized, warnings = normalize(records)

    write_csv(output_dir / "normalized_crypto_market_data.csv", normalized, OUTPUT_FIELDS)
    write_csv(output_dir / "coverage_warnings.csv", warnings, ["row", "field", "warning"])

    run_log = {
        "script": Path(__file__).name,
        "input_path": str(input_path),
        "output_dir": str(output_dir),
        "record_count": len(records),
        "warning_count": len(warnings),
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    (output_dir / "run_log.json").write_text(json.dumps(run_log, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

