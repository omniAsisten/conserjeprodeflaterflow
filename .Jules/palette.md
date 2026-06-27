## 2025-05-15 - [Keyboard-Accessible Custom Cursors]
**Learning:** Custom cursor implementations often break accessibility by hiding the system pointer without providing keyboard feedback. Snapping the custom cursor to the center of focused elements during `focusin` events restores visual feedback for keyboard users and creates a cohesive interactive experience.
**Action:** Always sync custom cursor positions with the `getBoundingClientRect()` center of focused elements in the `focusin` event listener.
