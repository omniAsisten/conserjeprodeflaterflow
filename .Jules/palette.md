# Palette's Journal

## 2025-05-15 - Custom Cursor Accessibility & Keyboard Snapping
**Learning:** When using a custom cursor (cursor: none), keyboard focus indicators are critical; syncing the cursor to focus events via 'focusin' creates a bridge between mouse and keyboard interaction modes.
**Action:** Implement 'focus-snapping' logic in custom cursor scripts where the cursor jumps to the center of the focused element, and ensure robust 'focusin/out' state management to prevent visual artifacts when transitioning between input modes.
