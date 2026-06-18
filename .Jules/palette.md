## 2026-06-18 - Accessible Custom Cursor Snapping
**Learning:** Custom 'cursor: none' implementations often break the 'bridge' between mouse and keyboard interaction. By syncing the cursor position to focused elements via 'focusin', we can maintain the visual identity of the brand while ensuring keyboard users are not left with a 'ghost' cursor or missing feedback.
**Action:** When implementing custom cursors, always add a 'focusin' listener to snap the cursor to the active element and ensure high-visibility focus rings are present to complement the custom indicator.
