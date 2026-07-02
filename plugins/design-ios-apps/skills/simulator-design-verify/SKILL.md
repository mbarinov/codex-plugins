---
name: simulator-design-verify
description: "Use when the user asks to verify a running SwiftUI iOS app in Simulator with screenshots, UI tree inspection, device-size checks, Dynamic Type checks, or accessibility evidence."
---

# Simulator Design Verify

Use this when the user asks whether an implemented iOS UI works, matches a design, or holds up across devices.

## XcodeBuildMCP Flow

Prefer XcodeBuildMCP tools when available.

1. Show session defaults before first build, run, or test.
2. If project/workspace, scheme, and simulator are configured, build and run.
3. Verify launch with UI description or screenshot before interacting.
4. Capture screenshots and UI descriptions for each target state.
5. Save evidence paths and summarize blockers.

If XcodeBuildMCP is not available, use the local `simctl` helper for screenshot evidence and name the missing UI-tree verification gap:

```bash
node plugins/design-ios-apps/scripts/run-simulator-design-capture --device booted --states primary,loading,error --output .design-ios-apps/captures
```

## Verification Matrix

Use `../../references/rubrics/simulator-verification.md`.

Minimum default matrix:

- iPhone small or compact-width target.
- iPhone current default target.
- iPhone large target.
- iPad regular-width target when the app supports iPad.
- Light and dark mode where relevant.
- Default, large, and at least one accessibility Dynamic Type size.

## Screenshot Comparison

- Compare the same viewport, state, data, color scheme, content size category, and orientation.
- Do not judge from separate mental screenshots. Put reference and implementation evidence side by side when possible.
- Use `scripts/compare-screenshots.mjs` only for exact byte/hash comparison; use visual inspection for design quality.
- Use `scripts/run-simulator-design-capture` to produce a capture manifest when only `simctl` is available.

## Output

```markdown
**Simulator Verification**
- Build/run:
- Devices:
- States:
- Typography/Dynamic Type:
- Accessibility:
- Findings:
- Artifacts:
```

Use `passed` only when there are no unresolved P0/P1/P2 issues in the requested verification scope.
