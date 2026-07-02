# Simulator Verification Rubric

## Required Evidence

- Project/workspace, scheme, configuration, simulator model, runtime, orientation, color scheme, content size category, and app state.
- Screenshot for every accepted state.
- UI tree or accessibility description for interactive screens.
- Notes for any state that could not be reached.

## Device Matrix

Default targets:

- Small iPhone compact width.
- Current standard iPhone.
- Large iPhone.
- iPad regular width when supported.

Use available local simulator names instead of assuming exact devices.

## State Matrix

Capture the primary task plus relevant:

- loading
- empty
- error
- permission denied
- form validation
- selected/active
- disabled
- modal/sheet
- keyboard shown

## Dynamic Type

At minimum:

- default content size
- large content size
- one accessibility content size

Flag clipping, overlap, unreachable actions, excessive truncation, and hierarchy collapse.

## Pass Criteria

Use `passed` only when:

- the requested screen or flow builds and launches
- every requested state has screenshot evidence or a named blocker
- no P0/P1/P2 issues remain in the requested verification scope
- residual P3 polish is listed separately
