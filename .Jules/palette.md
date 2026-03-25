## 2026-03-25 - [Keyboard-Aware Custom Cursor]
**Learning:** When using a custom cursor with 'cursor: none', keyboard users lose the visual delight of the custom interaction. Tracking 'focusin' events globally and moving the custom cursor to the focused element's center (via getBoundingClientRect) restores this experience and provides a clear focus indicator that complements the standard focus ring.
**Action:** Always pair mouse-tracking custom cursors with 'focusin' listeners to ensure visual continuity for keyboard navigation.
