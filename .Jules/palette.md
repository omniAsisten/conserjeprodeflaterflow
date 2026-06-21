## 2026-06-21 - Accessible Custom Cursors
**Learning:** Custom cursors (cursor: none) are often an accessibility nightmare for keyboard users. By bridging the custom cursor logic with the `focusin` event, we can "snap" the cursor to the focused element, providing a visual bridge between mouse and keyboard interaction modes that feels deliberate rather than broken.
**Action:** Always sync custom cursor positions with `focusin` events and ensure clear `focus-visible` indicators are present when the system cursor is hidden.
