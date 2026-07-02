#!/usr/bin/env node
const fs = require("fs");
const path = require("path");

const target = process.argv[2] || process.env.PLUGIN_EVAL_TARGET;
if (!target) {
  console.error("Usage: emit-ios-design-metric-pack.js <target>");
  process.exit(2);
}

function exists(relativePath) {
  return fs.existsSync(path.join(target, relativePath));
}

function read(relativePath) {
  return fs.readFileSync(path.join(target, relativePath), "utf8");
}

const requiredSkills = [
  "skills/index/SKILL.md",
  "skills/ios-design-brief/SKILL.md",
  "skills/ios-ideate/SKILL.md",
  "skills/ios-ui-critique/SKILL.md",
  "skills/ios-typography-audit/SKILL.md",
  "skills/ios-accessibility-audit/SKILL.md",
  "skills/swiftui-design-plan/SKILL.md",
  "skills/simulator-design-verify/SKILL.md",
  "skills/hig-check/SKILL.md"
];

const checks = [];
for (const skill of requiredSkills) {
  checks.push({
    id: `ios-design-required-${path.basename(path.dirname(skill))}`,
    category: "ios-design",
    severity: exists(skill) ? "info" : "error",
    status: exists(skill) ? "pass" : "fail",
    message: exists(skill) ? `${skill} is present.` : `${skill} is missing.`,
    evidence: [skill],
    remediation: exists(skill) ? [] : [`Add ${skill}.`]
  });
}

const contentChecks = [
  ["references/hig/source-registry.json", "Apple HIG source registry"],
  ["references/hig/checklists/typography.md", "Typography checklist"],
  ["references/hig/checklists/accessibility.md", "Accessibility checklist"],
  ["references/rubrics/simulator-verification.md", "Simulator verification rubric"],
  ["templates/accessibility-audit-uitest.swift", "XCTest accessibility audit template"],
  ["scripts/check-swiftui-typography.mjs", "SwiftUI typography static scan helper"],
  ["eval/benchmark-scenarios.json", "Starter benchmark scenarios"]
];

for (const [file, label] of contentChecks) {
  checks.push({
    id: `ios-design-artifact-${path.basename(file).replace(/[^a-z0-9]+/gi, "-").toLowerCase()}`,
    category: "ios-design",
    severity: exists(file) ? "info" : "warning",
    status: exists(file) ? "pass" : "warn",
    message: exists(file) ? `${label} is present.` : `${label} is missing.`,
    evidence: [file],
    remediation: exists(file) ? [] : [`Add ${file}.`]
  });
}

let metricScore = 0;
const expectedTerms = [
  "Typography",
  "Dynamic Type",
  "VoiceOver",
  "Simulator",
  "SwiftUI",
  "Human Interface Guidelines",
  "accessibility",
  "XcodeBuildMCP"
];

const searchableText = requiredSkills.filter(exists).map(read).join("\n");
for (const term of expectedTerms) {
  if (searchableText.includes(term)) metricScore += 1;
}

console.log(JSON.stringify({
  checks,
  metrics: [
    {
      id: "ios-design-topic-coverage",
      category: "ios-design",
      value: metricScore,
      unit: `of ${expectedTerms.length} expected terms`,
      band: metricScore >= 7 ? "good" : metricScore >= 5 ? "moderate" : "weak"
    }
  ],
  artifacts: []
}, null, 2));
