## 2026-02-14 - Keyboard focus tracking for custom cursors
**Learning:** When using `cursor: none` and implementing a custom visual cursor, keyboard users lose the default visual feedback of the cursor position. To maintain visual continuity and accessibility, the custom cursor should be programmatically moved to the center of the focused element during `focusin` events.
**Action:** Always pair mouse movement logic with `focusin`/`focusout` listeners to ensure the visual cursor tracks keyboard focus when the native cursor is hidden.
