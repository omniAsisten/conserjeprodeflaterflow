## 2025-05-15 - Synchronizing Custom Cursors with Keyboard Focus
**Learning:** When using `cursor: none` and implementing a custom visual cursor, keyboard users lose the visual indicator of where their focus is relative to the "pointer" experience. Simply adding focus rings is not enough for full visual continuity in immersive interfaces.
**Action:** Always pair `focusin` event listeners with custom cursor logic to move the visual cursor to the center of the focused element (`getBoundingClientRect()`). This creates a unified experience for both mouse and keyboard users.
