## 2025-05-14 - [Custom Cursor Accessibility]
**Learning:** Custom cursors implemented with 'cursor: none' often break visual feedback for keyboard-only users, as the custom element only tracks mouse events.
**Action:** Always synchronize custom cursor position with 'focusin' events and provide a distinct visual state (e.g., slightly larger scale or border) to bridge the gap between mouse and keyboard interaction modes.
