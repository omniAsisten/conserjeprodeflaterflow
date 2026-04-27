## 2026-04-27 - Custom Cursor Keyboard Synchronization
**Learning:** When using a custom cursor (cursor: none), keyboard focus indicators are critical because the visual pointer is hidden; syncing the cursor to focus events creates a bridge between mouse and keyboard interaction modes.
**Action:** Implement focusin listeners to snap custom cursors to interactive elements and provide explicit :focus-visible styles to ensure accessible feedback.
