## 2024-06-23 - [Keyboard-Aware Custom Cursor]
**Learning:** When using a custom cursor (`cursor: none`), keyboard focus indicators are critical. Syncing the custom cursor to focus events (`focusin`) creates a bridge between mouse and keyboard interaction modes, making the experience feel unified and accessible rather than disconnected.
**Action:** Always implement `focusin` snapping logic when implementing custom cursors to ensure keyboard users benefit from the same visual polish as mouse users.
