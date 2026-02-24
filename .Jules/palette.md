## 2025-05-14 - Synchronizing Custom Cursors with Keyboard Focus
**Learning:** When using a custom cursor (implementing `cursor: none`), the visual cursor remains stagnant during keyboard navigation, creating a disconnect for users. Supplementing mouse movement logic with `focusin` and `focusout` listeners allows the cursor to track keyboard focus.
**Action:** Always implement focus listeners alongside mouse listeners for custom cursors. Use `getBoundingClientRect()` to center the cursor on the focused element and apply relevant hover/focus visual states.
