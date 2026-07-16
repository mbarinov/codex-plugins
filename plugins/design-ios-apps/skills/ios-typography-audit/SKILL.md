---
name: ios-typography-audit
description: "Use when the user asks to audit iOS typography, Dynamic Type behavior, hierarchy, truncation, line length, custom fonts, or SwiftUI text implementation."
---

# iOS Typography Audit

Use this when typography quality is part of the request or when an iOS design critique needs a dedicated type pass.

## Sources

Start with `../../references/hig/checklists/typography.md`. Check current Apple Typography and Accessibility guidance when the result depends on current platform behavior.

## Audit Lenses

- Semantic hierarchy: title, section, body, metadata, control labels, helper text.
- Dynamic Type: text scales without clipping, overlap, or unusable rows.
- SwiftUI implementation: semantic text styles, `@ScaledMetric`, project tokens, and accessible labels.
- Fixed-size risks: hard-coded `.font(.system(size:))`, fixed-height text containers, brittle `.lineLimit(1)`, excessive `.minimumScaleFactor`.
- UIKit risks: raw `UIFont.systemFont(ofSize:)`, unscaled custom fonts, and labels that do not use preferred text styles or `UIFontMetrics`.
- Readability: line length, spacing, contrast, text density, wrapping, localization expansion.
- Custom fonts: licensing, availability, fallback, scaling behavior, and whether they fit iOS conventions.

## Static Scan Helper

For SwiftUI code, run:

```bash
node plugins/design-ios-apps/scripts/check-swiftui-typography <path-to-swift-source-or-project>
```

The scanner covers common SwiftUI and UIKit font-size, fixed-size, truncation, and Dynamic Type range risks. Use it as a signal, not a substitute for visual review.

## Output

```markdown
**Typography Findings**
- [P1] Issue title
  Evidence:
  Impact:
  SwiftUI fix:

**Dynamic Type Matrix**
- Default:
- Large:
- Accessibility sizes:

**Residual Gaps**
- ...
```
