## 2026-05-07 - Synchronizing Custom Cursor with Keyboard Focus
**Learning:** When using a custom cursor (cursor: none), keyboard focus indicators are critical; syncing the cursor to focus events creates a bridge between mouse and keyboard interaction modes. Resetting the keyboard navigation flag and re-evaluating hover states on mousemove prevents "sticky" UI states during input mode transitions.
**Action:** Always implement a focusin listener to snap custom cursors to focused elements and reset state on mousemove.
