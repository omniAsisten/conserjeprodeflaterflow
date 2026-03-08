## 2025-05-15 - Enhancing Keyboard Navigation with Custom Cursors

**Learning:** When a custom cursor is active (using `cursor: none`), keyboard focus indicators are often overlooked. To maintain visual continuity for users navigating by keyboard, the custom cursor should track and center itself on the focused element.

**Action:** Always pair custom mouse-tracking logic with `focusin` and `focusout` listeners that update the custom cursor position via `getBoundingClientRect()` and apply relevant interaction states (like scaling) to the cursor.
