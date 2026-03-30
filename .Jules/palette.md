## 2025-05-14 - Dual-Mode Custom Cursor Snapping
**Learning:** Custom cursors that only follow the mouse are inaccessible to keyboard users. Snapping the cursor to the focused element's center during keyboard navigation (tabbing) provides necessary visual feedback and maintains the "modern" feel for all users.
**Action:** Use a global `focusin` listener to update custom cursor coordinates to the `getBoundingClientRect()` center of `<a>` and `<button>` elements, and toggle an `isKeyboard` flag to differentiate from mouse movement.
