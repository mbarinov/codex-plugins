#!/usr/bin/env python3
"""Analyze user-supplied crypto token unlock schedules."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


FIELD_ALIASES = {
    "event_date": ("event_date", "unlock_date", "date"),
    "asset": ("asset", "name", "token"),
    "symbol": ("symbol", "ticker"),
    "category": ("category", "allocation", "bucket"),
    "token_amount": ("token_amount", "amount", "tokens", "unlock_amount"),
    "supply": ("supply", "circulating_supply", "total_supply"),
    "price": ("price", "price_usd"),
    "volume_24h": ("volume_24h", "volume", "daily_volume"),
    "source": ("source", "provider"),
    "as_of": ("as_of", "timestamp", "data_as_of"),
}

SCHEDULE_FIELDS = [
    "event_date",
    "asset",
    "symbol",
    "category",
    "token_amount",
    "supply",
    "price",
    "volume_24h",
    "notional_usd",
    "pct_supply",
    "pct_volume_24h",
    "source",
    "as_of",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", help="CSV or JSON file containing token unlock records")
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
            records = payload.get("records", payload.get("unlocks", payload.get("data")))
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


def parse_number(value: Any) -> float | None:
    if value in (None, ""):
        return None
    text = str(value).strip().replace(",", "").replace("$", "")
    if text.endswith("%"):
        text = text[:-1]
    try:
        return float(text)
    except ValueError:
        return None


def format_number(value: float | None) -> str:
    if value is None:
        return ""
    return f"{value:.6f}".rstrip("0").rstrip(".")


def normalize(records: list[dict[str, Any]]) -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    schedule: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    category_totals: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))

    for index, record in enumerate(records, start=1):
        raw = {field: first_value(record, aliases) for field, aliases in FIELD_ALIASES.items()}
        amount = parse_number(raw["token_amount"])
        supply = parse_number(raw["supply"])
        price = parse_number(raw["price"])
        volume = parse_number(raw["volume_24h"])

        notional = amount * price if amount is not None and price is not None else None
        pct_supply = amount / supply if amount is not None and supply not in (None, 0) else None
        pct_volume = notional / volume if notional is not None and volume not in (None, 0) else None

        row = {
            "event_date": str(raw["event_date"]).strip(),
            "asset": str(raw["asset"]).strip(),
            "symbol": str(raw["symbol"]).strip(),
            "category": str(raw["category"] or "Unspecified").strip(),
            "token_amount": format_number(amount),
            "supply": format_number(supply),
            "price": format_number(price),
            "volume_24h": format_number(volume),
            "notional_usd": format_number(notional),
            "pct_supply": format_number(pct_supply),
            "pct_volume_24h": format_number(pct_volume),
            "source": str(raw["source"]).strip(),
            "as_of": str(raw["as_of"]).strip(),
        }

        for required in ("event_date", "asset", "symbol", "token_amount", "source", "as_of"):
            if not row[required]:
                warnings.append({
                    "row": str(index),
                    "field": required,
                    "warning": "missing recommended field",
                })
        if amount is None:
            warnings.append({"row": str(index), "field": "token_amount", "warning": "token amount is missing or not numeric"})
        if price is None:
            warnings.append({"row": str(index), "field": "price", "warning": "price missing; notional pressure unavailable"})
        if volume in (None, 0):
            warnings.append({"row": str(index), "field": "volume_24h", "warning": "volume missing or zero; volume pressure unavailable"})

        category_totals[row["category"]]["token_amount"] += amount or 0.0
        category_totals[row["category"]]["notional_usd"] += notional or 0.0
        schedule.append(row)

    summary = [
        {
            "category": category,
            "token_amount": format_number(values["token_amount"]),
            "notional_usd": format_number(values["notional_usd"]),
            "event_count": str(sum(1 for row in schedule if row["category"] == category)),
        }
        for category, values in sorted(category_totals.items())
    ]
    return schedule, summary, warnings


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
    schedule, summary, warnings = normalize(records)
    write_csv(output_dir / "unlock_schedule.csv", schedule, SCHEDULE_FIELDS)
    write_csv(output_dir / "unlock_summary.csv", summary, ["category", "token_amount", "notional_usd", "event_count"])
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

