## 2026-04-23 - [Keyboard-Aware Custom Cursors]
**Learning:** Custom cursors that only follow mouse movement create a disconnected experience for keyboard users, as the visual pointer remains static while focus moves. Snapping the cursor to the center of focused elements during keyboard navigation restores visual feedback and "delight" for accessibility-conscious users.
**Action:** Always implement a `focusin` listener when using custom cursors to update the cursor's target coordinates to the center of the focused element.
