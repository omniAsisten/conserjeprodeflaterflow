## 2026-06-04 - Universal Keyboard Focus Experience
**Learning:** In interfaces with custom cursors (cursor: none), keyboard users often lose visual orientation if focus indicators are subtle or if the custom cursor remains stationary. Syncing the custom cursor position to focus events ('focusin') creates a bridge between mouse and keyboard interaction modes, making the experience feel intentional for everyone.
**Action:** Always implement a 'cursor snapping' mechanism for focus events when using custom cursors, ensuring the cursor moves to the center of the focused element.
