#!/usr/bin/env python3
"""Shared helpers for Crypto Investing deterministic scripts."""

from __future__ import annotations

import argparse
import csv
import html
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


def parse_common_help() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()


def load_records(path: Path, list_keys: tuple[str, ...] = ("records", "data")) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8") as handle:
            return [dict(row) for row in csv.DictReader(handle)]
    if path.suffix.lower() == ".json":
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, list):
            return [record for record in payload if isinstance(record, dict)]
        if isinstance(payload, dict):
            for key in list_keys:
                records = payload.get(key)
                if isinstance(records, list):
                    return [record for record in records if isinstance(record, dict)]
            return [payload]
    raise ValueError("input_path must be a CSV or JSON file")


def load_json_object(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("input JSON must contain an object")
    return payload


def first_value(record: dict[str, Any], aliases: Iterable[str]) -> Any:
    lowered = {str(key).strip().lower(): value for key, value in record.items()}
    for alias in aliases:
        if alias in lowered and lowered[alias] not in (None, ""):
            return lowered[alias]
    return ""


def parse_float(value: Any, default: float | None = None) -> float | None:
    if value in (None, ""):
        return default
    text = str(value).strip().replace(",", "").replace("$", "")
    if text.endswith("%"):
        text = text[:-1]
    try:
        return float(text)
    except ValueError:
        return default


def format_number(value: float | None) -> str:
    if value is None:
        return ""
    return f"{value:.6f}".rstrip("0").rstrip(".")


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fieldnames})


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def ensure_output_dir(raw_path: str) -> Path:
    output_dir = Path(raw_path).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def write_run_log(target_dir: Path, **payload: Any) -> None:
    payload.setdefault("generated_at", utc_now())
    write_json(target_dir / "run_log.json", payload)


def html_escape(value: Any) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def copy_support_file(source: Path, output_dir: Path) -> Path:
    destination = output_dir / source.name
    shutil.copy2(source, destination)
    return destination


def warning(row: int | str, field: str, message: str) -> dict[str, str]:
    return {"row": str(row), "field": field, "warning": message}


if __name__ == "__main__":
    parse_common_help()
