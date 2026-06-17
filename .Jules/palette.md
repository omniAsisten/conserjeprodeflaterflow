## 2026-06-17 - Enhancing Custom Cursor with Keyboard Focus Snapping
**Learning:** In interfaces using a 'cursor: none' approach with a custom element, keyboard navigation can feel disconnected if the visual cursor doesn't follow the focus. Syncing the cursor to 'focusin' events via event delegation creates a unified interaction model.
**Action:** Always include 'focusin' and 'focusout' listeners when implementing custom cursors to 'snap' the visual indicator to the focused element's center, ensuring keyboard users receive the same high-quality visual feedback as mouse users.
