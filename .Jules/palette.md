## 2025-01-24 - Custom Cursor Keyboard Snapping
**Learning:** In interfaces with hidden native cursors and stylized custom cursors, keyboard users lose the visual continuity of the "pointer". Snapping the custom cursor to the center of the focused element via `focusin` events restores this continuity.
**Action:** Always pair `cursor: none` logic with a global `focusin` listener that updates the custom cursor's `mouseX/mouseY` coordinates to the center of the `document.activeElement` using `getBoundingClientRect()`.
