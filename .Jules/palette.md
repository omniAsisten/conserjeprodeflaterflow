## 2026-02-19 - Keyboard-Accessible Custom Cursors
**Learning:** When using `cursor: none` and a custom visual cursor, keyboard users lose the visual indicator of where they are unless the custom cursor is explicitly programmed to track focus. Supplementing focus states with the custom cursor maintains visual continuity and delight for all users.
**Action:** Always pair mouse movement logic with focusin/focusout listeners to move the custom cursor to the focused element's position.
