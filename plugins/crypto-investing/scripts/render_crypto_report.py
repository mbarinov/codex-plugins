#!/usr/bin/env python3
"""Render a local HTML crypto diligence report from a supplied JSON spec and optional CSV tables."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Any

from crypto_script_utils import (
    copy_support_file,
    ensure_output_dir,
    html_escape,
    load_json_object,
    write_run_log,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec_path", help="JSON report spec")
    parser.add_argument("--output-dir", default="output", help="Directory for output artifacts")
    return parser.parse_args()


def render_table(path: Path) -> str:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        return "<p class=\"empty\">No rows supplied.</p>"
    headers = rows[0].keys()
    head = "".join(f"<th>{html_escape(header)}</th>" for header in headers)
    body_rows = []
    for row in rows:
        cells = "".join(f"<td>{html_escape(row.get(header, ''))}</td>" for header in headers)
        body_rows.append(f"<tr>{cells}</tr>")
    return f"<div class=\"table-wrap\"><table><thead><tr>{head}</tr></thead><tbody>{''.join(body_rows)}</tbody></table></div>"


def paragraph_list(items: list[Any]) -> str:
    if not items:
        return "<p class=\"empty\">No items supplied.</p>"
    return "<ul>" + "".join(f"<li>{html_escape(item)}</li>" for item in items) + "</ul>"


def section(title: str, content: str) -> str:
    return f"<section><h2>{html_escape(title)}</h2>{content}</section>"


def render_report(spec: dict[str, Any], spec_path: Path, output_dir: Path) -> tuple[str, list[str]]:
    title = str(spec.get("title") or "Crypto Investing Report")
    subtitle = str(spec.get("subtitle") or "Research support; not financial advice.")
    scope = spec.get("scope", [])
    source_posture = spec.get("source_posture", [])
    summary = spec.get("summary", [])
    risks = spec.get("risks", [])
    missing_inputs = spec.get("missing_inputs", [])
    next_steps = spec.get("next_steps", [])
    tables = spec.get("tables", [])
    copied_files: list[str] = []

    table_sections = []
    if isinstance(tables, list):
        for table in tables:
            if not isinstance(table, dict):
                continue
            raw_path = table.get("path")
            if not raw_path:
                continue
            table_path = (spec_path.parent / str(raw_path)).resolve()
            copied = copy_support_file(table_path, output_dir)
            copied_files.append(str(copied))
            table_title = str(table.get("title") or table_path.stem)
            table_sections.append(section(table_title, render_table(table_path)))

    css = """
body{margin:0;font-family:Inter,Arial,sans-serif;background:#f7f7f5;color:#15171a;line-height:1.45}
main{max-width:1120px;margin:0 auto;padding:32px 20px 56px}
header{border-bottom:3px solid #f7931a;padding-bottom:18px;margin-bottom:24px}
h1{font-size:34px;margin:0 0 8px}
h2{font-size:19px;margin:0 0 12px}
section{background:#fff;border:1px solid #deded8;border-radius:8px;padding:18px;margin:14px 0}
.meta{color:#555b64;margin:0}
.empty{color:#777}
ul{margin:0;padding-left:20px}
li{margin:6px 0}
.table-wrap{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{text-align:left;border-bottom:1px solid #e5e5df;padding:8px;vertical-align:top}
th{background:#faf3e8;color:#1f2937}
.notice{font-weight:600;color:#7a3d00}
"""
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html_escape(title)}</title>
  <style>{css}</style>
</head>
<body>
  <main>
    <header>
      <h1>{html_escape(title)}</h1>
      <p class="meta">{html_escape(subtitle)}</p>
      <p class="notice">Research support only. Not personalized financial, legal, tax, custody, wallet, or trade-execution advice.</p>
    </header>
    {section("Scope", paragraph_list(scope if isinstance(scope, list) else [scope]))}
    {section("Source Posture", paragraph_list(source_posture if isinstance(source_posture, list) else [source_posture]))}
    {section("Executive Summary", paragraph_list(summary if isinstance(summary, list) else [summary]))}
    {''.join(table_sections)}
    {section("Risks And Disconfirmers", paragraph_list(risks if isinstance(risks, list) else [risks]))}
    {section("Missing Inputs", paragraph_list(missing_inputs if isinstance(missing_inputs, list) else [missing_inputs]))}
    {section("Next Steps", paragraph_list(next_steps if isinstance(next_steps, list) else [next_steps]))}
  </main>
</body>
</html>
"""
    return html, copied_files


def main() -> None:
    args = parse_args()
    spec_path = Path(args.spec_path).expanduser().resolve()
    output_dir = ensure_output_dir(args.output_dir)
    spec = load_json_object(spec_path)
    html, copied_files = render_report(spec, spec_path, output_dir)
    report_path = output_dir / "crypto_report.html"
    report_path.write_text(html, encoding="utf-8")
    write_run_log(
        output_dir,
        script=Path(__file__).name,
        spec_path=str(spec_path),
        output_dir=str(output_dir),
        report_path=str(report_path),
        copied_support_files=copied_files,
    )


if __name__ == "__main__":
    main()
