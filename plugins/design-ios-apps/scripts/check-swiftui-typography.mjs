#!/usr/bin/env node
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, extname } from "node:path";

const target = process.argv[2];
if (!target) {
  console.error("Usage: check-swiftui-typography.mjs <swift-file-or-directory>");
  process.exit(2);
}

function collectSwiftFiles(path) {
  const stat = statSync(path);
  if (stat.isFile()) return extname(path) === ".swift" ? [path] : [];
  if (!stat.isDirectory()) return [];
  return readdirSync(path).flatMap((entry) => collectSwiftFiles(join(path, entry)));
}

const checks = [
  {
    id: "raw-system-font-size",
    severity: "warning",
    pattern: /\.font\s*\(\s*\.system\s*\(\s*size\s*:/,
    message: "Raw `.font(.system(size:))` can bypass semantic Dynamic Type unless scaling is handled."
  },
  {
    id: "custom-font",
    severity: "warning",
    pattern: /\.font\s*\(\s*\.custom\s*\(/,
    message: "Custom fonts need explicit scaling, fallback, and legibility checks."
  },
  {
    id: "single-line-limit",
    severity: "warning",
    pattern: /\.lineLimit\s*\(\s*1\s*\)/,
    message: "`.lineLimit(1)` can hide meaningful text under Dynamic Type or localization."
  },
  {
    id: "minimum-scale-factor",
    severity: "info",
    pattern: /\.minimumScaleFactor\s*\(/,
    message: "Minimum scale factors should not be the primary large-text strategy."
  },
  {
    id: "fixed-height-frame",
    severity: "warning",
    pattern: /\.frame\s*\([^)]*height\s*:/,
    message: "Fixed-height containers can clip scaled text."
  }
];

const findings = [];
for (const file of collectSwiftFiles(target)) {
  const lines = readFileSync(file, "utf8").split(/\r?\n/);
  lines.forEach((line, index) => {
    for (const check of checks) {
      if (check.pattern.test(line)) {
        findings.push({
          ...check,
          file,
          line: index + 1,
          snippet: line.trim()
        });
      }
    }
  });
}

console.log(JSON.stringify({
  tool: "check-swiftui-typography",
  target,
  findingCount: findings.length,
  findings
}, null, 2));

process.exit(0);
