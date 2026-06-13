## 2026-06-13 - [Keyboard-Responsive Custom Cursor]
**Learning:** In interfaces with custom cursors (cursor: none), keyboard focus becomes visually disconnected if the custom cursor doesn't react to focus events. Snapping the custom cursor to the center of a focused element creates a cohesive experience between mouse and keyboard interaction modes.
**Action:** Always listen for `focusin` events when implementing custom cursors and snap the visual cursor to the focused element's coordinates.
