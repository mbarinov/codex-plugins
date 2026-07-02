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
