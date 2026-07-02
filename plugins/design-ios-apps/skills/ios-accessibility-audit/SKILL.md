---
name: ios-accessibility-audit
description: "Use when the user asks to audit iOS accessibility for Dynamic Type, VoiceOver structure, labels, traits, contrast, touch targets, motion, or XCTest accessibility checks."
---

# iOS Accessibility Audit

Use this for accessibility-focused review of iOS screenshots, SwiftUI code, or running apps.

## Evidence Levels

- Screenshot only: report visual and likely accessibility risks, not compliance.
- Code available: inspect labels, traits, roles, focus order, Dynamic Type support, and fixed layout risks.
- Simulator available: capture screenshots, UI tree, and interaction behavior.
- XCTest available: add or run an accessibility audit test using `../../templates/accessibility-audit-uitest.swift`.

## Required Checks

Use `../../references/hig/checklists/accessibility.md`.

Always consider:

- Dynamic Type and larger accessibility sizes.
- VoiceOver label, trait, hint, and reading order.
- Sufficient contrast in normal, dark, and high-contrast settings where possible.
- Touch targets and spacing.
- Reduced motion and animation alternatives.
- Error messages and form recovery.
- State changes that need announcements.
- Localization and longer text.

## Output

Separate confirmed issues from likely risks:

```markdown
**Confirmed Issues**
- ...

**Likely Risks**
- ...

**Simulator or XCTest Evidence**
- ...

**Limits**
- ...
```

Do not claim WCAG, App Store, or Apple accessibility compliance unless the evidence supports it.
