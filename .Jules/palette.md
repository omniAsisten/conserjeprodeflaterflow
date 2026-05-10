## 2025-05-15 - Enhancing Keyboard Navigation with Custom Cursors
**Learning:** When using a custom cursor (`cursor: none`), keyboard focus indicators are critical; syncing the cursor to focus events creates a bridge between mouse and keyboard interaction modes.
**Action:** Implement a `focusin` listener that moves the custom cursor to the focused element's position and adds a visual "focus" state to the cursor.
