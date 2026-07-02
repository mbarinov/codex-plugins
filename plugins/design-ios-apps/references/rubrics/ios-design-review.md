# iOS Design Review Rubric

Prioritize findings by user impact, not personal preference.

## P0

- Core task impossible.
- Severe accessibility failure that blocks use.
- Screen cannot render, is blank, or important content is hidden.

## P1

- Navigation, hierarchy, or primary action is unclear.
- Important text clips or becomes unreadable under expected device or Dynamic Type conditions.
- VoiceOver structure is likely wrong for a core workflow.
- Control affordance or target size creates repeated interaction failure.

## P2

- Typography hierarchy is weak but task still works.
- Layout is cramped on smaller devices.
- iPad layout wastes space or stretches awkwardly.
- State, empty, error, or loading behavior is underdesigned.
- SwiftUI implementation is likely brittle but fixable.

## P3

- Minor polish, spacing, copy, icon alignment, or surface treatment issues.

## Required Surfaces

- HIG and platform fit.
- Navigation and task clarity.
- Typography and Dynamic Type.
- Accessibility and assistive-technology structure.
- Layout across compact and regular widths.
- State coverage.
- SwiftUI feasibility.
