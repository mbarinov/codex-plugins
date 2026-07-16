---
name: ios-ui-critique
description: "Use when the user asks to critique an iOS screenshot, mockup, Figma frame, or Simulator capture for HIG fit, hierarchy, typography, accessibility, and SwiftUI feasibility."
---

# iOS UI Critique

Use this for user-facing critique of an iOS screen, flow, mockup, or Simulator screenshot.

## Evidence First

- Inspect the actual image, screenshot, mockup, or running app capture before writing findings.
- If the target is a running app, prefer `../simulator-design-verify/SKILL.md` for fresh screenshots and UI tree evidence.
- If the user asks about typography specifically, include `../ios-typography-audit/SKILL.md`.
- If the user asks about accessibility specifically, include `../ios-accessibility-audit/SKILL.md`.

## Review Surfaces

Use `../../references/rubrics/ios-design-review.md`.

Always cover:

- HIG/platform fit
- information hierarchy and navigation clarity
- typography and Dynamic Type resilience
- accessibility and assistive-technology risks
- touch target and control affordance quality
- device-size behavior, especially iPhone small and iPad
- SwiftUI implementation feasibility

## Output

Lead with findings ordered by severity:

```markdown
**Findings**
- [P1] Issue title
  Evidence:
  Impact:
  Fix:

**What Works**
- ...

**Verification Gaps**
- ...

**SwiftUI Notes**
- ...
```

Do not present taste as fact. Tie every finding to visible evidence, Apple guidance, accessibility impact, or SwiftUI constraints.
