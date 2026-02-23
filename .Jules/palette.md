## 2026-02-23 - Keyboard-aware custom cursors
**Learning:** In interfaces where the native cursor is hidden (`cursor: none`) in favor of a custom visual element, keyboard navigation can feel disconnected if the visual cursor remains static at the last mouse position.
**Action:** Always implement `focusin` listeners to move the custom cursor element to the center of the focused element (using `getBoundingClientRect()`). This provides visual continuity and reinforces the focus state for all users.
