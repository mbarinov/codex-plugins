#!/usr/bin/env node
import https from "node:https";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const registryPath = join(scriptDir, "..", "references", "hig", "source-registry.json");
const registry = JSON.parse(readFileSync(registryPath, "utf8"));

function checkUrl(url) {
  return new Promise((resolve) => {
    const request = https.request(url, { method: "HEAD" }, (response) => {
      resolve({ url, statusCode: response.statusCode });
      response.resume();
    });
    request.on("error", (error) => resolve({ url, error: error.message }));
    request.setTimeout(10000, () => {
      request.destroy(new Error("timeout"));
    });
    request.end();
  });
}

const results = [];
for (const source of registry.sources) {
  results.push({
    topic: source.topic,
    title: source.title,
    ...(await checkUrl(source.url))
  });
}

console.log(JSON.stringify({
  checkedAt: new Date().toISOString(),
  registryVerifiedAt: registry.verifiedAt,
  results
}, null, 2));
