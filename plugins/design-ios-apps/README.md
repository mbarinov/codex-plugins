# Design iOS Apps

Design iOS Apps is a Codex plugin for HIG-aware iOS and iPadOS app design. It helps critique screenshots, plan SwiftUI implementations, audit typography and accessibility, and verify running apps in Xcode Simulator.

## What it covers

- Apple Human Interface Guidelines-aware design guidance with current-source checks
- SwiftUI-first design planning and implementation review
- UI critique for screenshots, mockups, and Simulator captures
- Typography checks, including Dynamic Type and text truncation
- Accessibility checks for contrast, labels, VoiceOver structure, touch targets, motion, and XCTest audits
- Device-size validation across iPhone and iPad simulator targets
- Screenshot capture, comparison, and design-to-implementation feedback loops
- XcodeBuildMCP-backed Simulator workflows when available
- Native plugin-eval benchmark scenarios and report scoring for repeatable quality checks

## Example prompts

```text
@Design iOS Apps Critique this settings screen for HIG fit, typography, and accessibility.
```

```text
@Design iOS Apps Plan this selected mockup as SwiftUI components, states, and previews.
```

```text
@Design iOS Apps Verify this app in Simulator across small iPhone, large iPhone, and iPad.
```

## Structure

```text
.codex-plugin/plugin.json
.mcp.json
agents/openai.yaml
assets/
skills/
references/
scripts/
templates/
eval/
```

The plugin composes with Product Design for broad visual ideation and Build iOS Apps for SwiftUI implementation, debugging, and simulator mechanics when those plugins are installed. This plugin owns the iOS-specific HIG, typography, accessibility, and simulator-design-verification layer.

## Verification Helpers

Run the static typography scanner against Swift sources:

```bash
node plugins/design-ios-apps/scripts/check-swiftui-typography <swift-file-or-project>
```

Check and optionally refresh Apple HIG source hashes:

```bash
node plugins/design-ios-apps/scripts/refresh-hig-sources
node plugins/design-ios-apps/scripts/refresh-hig-sources --update
```

Capture Simulator screenshots with `simctl` when XcodeBuildMCP UI automation is not available:

```bash
node plugins/design-ios-apps/scripts/run-simulator-design-capture --device booted --states primary,error --output .design-ios-apps/captures
```

Run the native plugin-eval benchmark from the repository root:

```bash
node ~/.codex/plugins/cache/openai-curated-remote/plugin-eval/0.1.2/scripts/plugin-eval.js benchmark plugins/design-ios-apps --config plugins/design-ios-apps/.plugin-eval/benchmark.json --format markdown
```
