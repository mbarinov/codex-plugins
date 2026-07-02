---
name: hig-check
description: "Use when the user asks to check current Apple Human Interface Guidelines sources or apply source-linked iOS design rules to a design question."
---

# HIG Check

Use this when the answer depends on current Apple Human Interface Guidelines, platform design updates, or a specific HIG topic.

## Workflow

1. Identify the HIG topic: designing for iOS, layout, typography, accessibility, controls, color, materials, navigation, or Liquid Glass.
2. Read `../../references/hig/source-registry.json` and the matching local checklist.
3. If guidance may have changed or the user asks for current guidance, verify against official Apple sources before giving firm advice.
4. State whether the conclusion is:
   - directly sourced from current Apple guidance
   - inferred from Apple guidance plus implementation context
   - a design recommendation with limited source support

## Freshness

The source registry records the plugin author's last verification date and content hashes for official Apple source pages. Hashes are change signals, not a substitute for reading the current Apple page when the user asks for latest guidance or when new iOS releases are involved.

Use:

```bash
node plugins/design-ios-apps/scripts/refresh-hig-sources
```

to check source status and content-hash drift. Use `--update` after a human review of changed guidance to refresh the registry.
