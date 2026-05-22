## 2026-05-22 - Custom Cursor Keyboard Synchronization
**Learning:** Custom cursors (implemented with `cursor: none`) often create a disconnected experience for keyboard users. By synchronizing the custom cursor's position with the `focusin` event, we create a unified visual feedback loop that respects both input methods.
**Action:** Use a document-level `focusin` listener to reposition custom cursor elements over focused interactive components and apply distinct 'focus' visual states.
