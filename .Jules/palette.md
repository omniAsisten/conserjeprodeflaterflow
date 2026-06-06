## 2026-06-06 - Focus-Syncing Custom Cursors
**Learning:** In interfaces where the system cursor is hidden (`cursor: none`), custom cursors can become "lost" for keyboard users if they only respond to mouse events. Syncing the custom cursor to `focusin` events ensures visual continuity and feedback across interaction modes.
**Action:** Always implement a `focusin` listener to snap custom cursors to the center of interactive elements, ensuring keyboard users receive the same high-fidelity feedback as mouse users.
