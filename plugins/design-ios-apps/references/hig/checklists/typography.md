# Typography Checklist

Use this with Apple's current Typography and Accessibility HIG pages.

## Design Review

- Establish a clear type hierarchy for screen title, section title, body, metadata, control labels, helper text, and destructive or warning copy.
- Prefer platform text styles and system typography unless the product has a strong reason for custom fonts.
- Confirm body text remains readable on small iPhone screens without crowding.
- Avoid overusing tiny metadata text for primary information.
- Check line length, wrapping, and text density in real device widths.
- Verify localization expansion does not break controls or rows.

## Dynamic Type

- Review default, large, extra-large, and accessibility content sizes.
- Text should wrap or reflow before it truncates important content.
- Fixed-height rows, toolbars, chips, and cards need explicit large-text behavior.
- Be suspicious of `.lineLimit(1)` on meaningful labels.
- Avoid using `.minimumScaleFactor` as the main large-text strategy.

## SwiftUI Guidance

- Prefer `.font(.body)`, `.font(.headline)`, `.font(.title2)`, and project semantic text tokens over raw sizes.
- Use `@ScaledMetric` for measurements that must scale with text.
- For custom fonts, use a scaling strategy and fallback.
- Keep accessibility labels independent from visually truncated text where needed.

## Simulator Evidence

Capture the same screen in default and accessibility Dynamic Type sizes. Flag clipping, overlap, unreadable labels, cramped controls, and hierarchy collapse.
