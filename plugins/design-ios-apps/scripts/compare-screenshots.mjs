#!/usr/bin/env node
import { createHash } from "node:crypto";
import { readFileSync, statSync } from "node:fs";

const [left, right] = process.argv.slice(2);
if (!left || !right) {
  console.error("Usage: compare-screenshots.mjs <reference-image> <implementation-image>");
  process.exit(2);
}

function digest(path) {
  const data = readFileSync(path);
  return {
    path,
    bytes: statSync(path).size,
    sha256: createHash("sha256").update(data).digest("hex")
  };
}

const reference = digest(left);
const implementation = digest(right);
console.log(JSON.stringify({
  tool: "compare-screenshots",
  note: "Exact hash comparison only. Use visual inspection for design quality and pixel-level drift.",
  reference,
  implementation,
  exactMatch: reference.sha256 === implementation.sha256
}, null, 2));
