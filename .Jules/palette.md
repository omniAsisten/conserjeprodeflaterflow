## 2025-05-15 - Accessible Custom Cursors
**Learning:** Using `cursor: none` to implement a high-fidelity custom cursor effectively breaks the visual contract for keyboard users. To maintain accessibility, the custom cursor must be synced with `focusin` events to "snap" to focused elements, providing a visual proxy for the hidden system pointer.
**Action:** Always implement a global `focusin` listener when hiding the system cursor to track and highlight the `document.activeElement`.
