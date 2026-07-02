---
name: swiftui-design-plan
description: "Use when the user wants a selected iOS design direction, screenshot, or critique turned into a SwiftUI implementation plan with components, states, previews, typography, and accessibility."
---

# SwiftUI Design Plan

Use this when the user wants implementation guidance from a selected iOS design, critique, or mockup.

## Workflow

1. Identify the screen or flow and its source of visual truth.
2. Map the design to SwiftUI-native structures:
   - app shell, tabs, navigation stacks, split views, sheets
   - lists, forms, controls, grids, scroll views, toolbars
   - state, loading, empty, error, disabled, selected, and permission states
3. Define typography and tokens:
   - semantic text styles
   - Dynamic Type behavior
   - spacing and color tokens
4. Define accessibility:
   - labels, traits, hints, sort priority if needed
   - target sizes and VoiceOver order
   - reduced motion behavior
5. Define previews and simulator verification:
   - primary and secondary preview states
   - device matrix
   - screenshots to capture

## Composition

When Build iOS Apps is available, use its SwiftUI UI patterns, view refactor, simulator browser, and debugger workflows for implementation mechanics. This skill should supply the design and verification requirements they should satisfy.

## Output

```markdown
**SwiftUI Plan**
- App shell:
- Screen components:
- State model:
- Typography:
- Accessibility:
- Previews:
- Simulator verification:

**Implementation Order**
1. ...
```
