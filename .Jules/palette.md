## 2025-05-15 - Custom Cursor & Keyboard Synchronization
**Learning:** When using `cursor: none` for a custom branded experience, keyboard focus becomes invisible if the default browser outline is suppressed. Synchronizing the custom cursor's position to the focused element via `focusin` provides an intuitive bridge for keyboard users.
**Action:** Always include a `focusin` listener when implementing custom cursors to "snap" the cursor to the active element and apply distinct visual states for keyboard navigation.
