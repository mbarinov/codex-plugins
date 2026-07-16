---
name: ios-ideate
description: "Use when the user wants iOS-native design directions or visual exploration grounded in Apple HIG, SwiftUI feasibility, typography, and accessibility."
---

# iOS Ideate

Use this after the iOS design brief is confirmed and the user wants concept directions before implementation.

## Workflow

1. Inspect any provided screenshots, mockups, Figma exports, or existing app captures.
2. Check relevant Apple HIG topics through `../hig-check/SKILL.md` when current guidance matters.
3. Generate or describe three meaningfully different iOS-native directions.
4. For each direction, include:
   - navigation model
   - hierarchy strategy
   - typography strategy
   - accessibility risks
   - SwiftUI feasibility notes
   - expected iPhone and iPad behavior
5. Stop for selection before implementation planning.

## Design Constraints

- Prefer native SwiftUI controls and platform conventions unless the user explicitly wants a custom interaction.
- Do not make web-style dashboards look like iOS apps by putting everything in cards.
- Typography must be realistic at small device sizes and scale under Dynamic Type.
- Consider iPad layout from the beginning for universal apps.

When Product Design is available and the user wants image concepts, use its image ideation workflow as the visual generation engine, but constrain prompts with this plugin's iOS, HIG, typography, and SwiftUI rules.
