# Accessibility Checklist

Use this with Apple's current Accessibility HIG and XCTest accessibility audit documentation.

## Visual And Interaction

- Text and controls remain usable at larger Dynamic Type sizes.
- Interactive targets are large enough and spaced enough for reliable touch.
- Color is not the only state indicator.
- Contrast supports light and dark mode.
- Motion has reduced-motion alternatives when animation carries meaning.
- Error states explain what happened and how to recover.

## VoiceOver And Semantics

- Controls have useful labels, traits, and hints.
- Reading order matches visible hierarchy and task order.
- Decorative images are hidden from assistive technologies.
- Important state changes are announced or represented semantically.
- Grouping helps comprehension without hiding actionable children.

## Evidence Boundaries

- Screenshot review can find visual risks only.
- Code review can identify labels, traits, scaling, and layout constraints.
- Simulator UI tree review can confirm the exposed accessibility structure.
- XCTest accessibility audits add automated coverage but do not replace human task review.
