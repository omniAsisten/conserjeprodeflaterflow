## 2025-05-14 - Custom Cursor Keyboard Continuity
**Learning:** When using a custom cursor with `cursor: none`, keyboard users lose visual feedback unless the custom cursor is explicitly programmed to track focus. Using `focusin` to move the cursor to the center of the active element maintains the high-end "modern" feel while remaining accessible.
**Action:** Always pair `cursor: none` implementations with `focusin`/`focusout` listeners that move the custom cursor to `document.activeElement.getBoundingClientRect()`.
