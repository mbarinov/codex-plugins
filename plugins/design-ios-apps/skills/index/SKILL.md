---
name: index
description: "Use when a request should be routed across Design iOS Apps workflows for HIG-aware iOS design, SwiftUI planning, typography, accessibility, UI critique, or Simulator verification."
---

# Design iOS Apps Router

Use this skill when the user asks to design, critique, implement, or verify an iOS or iPadOS app UI.

## Routing

- New iOS app or feature design: use `../ios-design-brief/SKILL.md`, then `../ios-ideate/SKILL.md` or `../swiftui-design-plan/SKILL.md`.
- Screenshot, mockup, Figma frame, or Simulator capture critique: use `../ios-ui-critique/SKILL.md`.
- Typography-specific review: use `../ios-typography-audit/SKILL.md`.
- Accessibility-specific review: use `../ios-accessibility-audit/SKILL.md`.
- SwiftUI implementation guidance from a selected design: use `../swiftui-design-plan/SKILL.md`.
- Running app or Simulator evidence collection: use `../simulator-design-verify/SKILL.md`.
- Apple HIG freshness or rule lookup: use `../hig-check/SKILL.md`.

## Composition

When available, compose with these existing plugins instead of duplicating them:

- Product Design: broad brief gating, visual ideation, screenshot-backed product audits, and design QA structure.
- Build iOS Apps: SwiftUI UI patterns, simulator browser, debugger agent, SwiftUI refactor, performance audit, and Liquid Glass implementation review.

This plugin owns iOS-specific design judgment: Apple HIG grounding, typography, accessibility, SwiftUI feasibility, and Simulator-based evidence.

## Hard Rules

- Do not claim HIG compliance without checking current Apple guidance when the claim depends on current platform behavior.
- Do not claim full accessibility compliance from screenshots alone.
- Treat typography as a first-class audit surface, not a minor visual polish item.
- For implemented apps, prefer Simulator evidence over code-only opinion when the user asks whether the UI works.
- For SwiftUI guidance, prefer native controls, semantic text styles, Dynamic Type support, accessibility labels/traits, and previews.
