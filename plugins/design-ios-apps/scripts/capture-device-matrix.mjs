#!/usr/bin/env node
const args = process.argv.slice(2);
const scheme = args.includes("--scheme") ? args[args.indexOf("--scheme") + 1] : "";

console.log(JSON.stringify({
  tool: "capture-device-matrix",
  note: "This helper emits the recommended verification matrix. Use XcodeBuildMCP or xcrun simctl to execute captures.",
  scheme,
  devices: [
    "small iPhone compact width",
    "standard iPhone",
    "large iPhone",
    "iPad regular width"
  ],
  colorSchemes: ["light", "dark"],
  contentSizeCategories: ["default", "large", "accessibilityExtraLarge"],
  states: ["primary", "loading", "empty", "error", "keyboard", "modal"]
}, null, 2));
