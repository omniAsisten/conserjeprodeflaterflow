## 2026-06-20 - Custom Cursor Keyboard Snapping
**Learning:** Custom cursors (cursor: none) can be disorienting for keyboard users if they remain static or disconnected from the focused element. Snapping the cursor to the center of the focused element via `focusin` events creates a bridge between mouse and keyboard interaction modes, providing consistent visual feedback.
**Action:** Always implement `focusin` listeners when using custom cursors to sync the cursor position with the active element's coordinates.
