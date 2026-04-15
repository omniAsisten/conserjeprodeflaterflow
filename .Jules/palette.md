## 2025-04-15 - Enhancing Custom Cursor for Keyboard Navigation
**Learning:** Custom cursors that only follow the mouse are a major accessibility barrier. In projects with `cursor: none`, keyboard users lose all visual feedback of where they are unless the custom cursor is synchronized with focus events.
**Action:** Always implement `focusin` and `focusout` listeners to center the custom cursor on the currently focused element, and use an `isKeyboard` flag to toggle between mouse-tracking and element-snapping modes. Ensure `isKeyboard` is reset on any `mousemove`.
