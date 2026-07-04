## 2026-07-04 - [Accessibility: Custom Cursor Snapping]
**Learning:** Implementing custom cursors with `cursor: none` necessitates visual bridges for keyboard users. Syncing the cursor to `focusin` events via element-center snapping provides immediate visual feedback. However, state management must ensure `mousemove` takes precedence once the mouse moves to avoid "frozen" cursor states on hover.
**Action:** Use a unified `updateCursorVisuals` function and ensure `mousemove` listener always updates global coordinates, only delegating "snapping" to discrete focus events.
