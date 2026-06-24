## 2026-06-24 - Syncing Custom Cursor with Keyboard Focus
**Learning:** Custom cursor systems that hide the native pointer (`cursor: none`) create a disconnect for keyboard users if the visual cursor doesn't follow the focus ring. Synchronizing the cursor position with `focusin` events provides spatial continuity and makes the interface feel as responsive to keyboard navigation as it is to mouse movement.
**Action:** Always implement a `focusin` listener on the `document` that updates the custom cursor's coordinates to the center of the `activeElement` and applies the 'hover' visual state.
