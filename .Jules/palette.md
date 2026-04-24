## 2026-04-24 - [Keyboard-Aware Custom Cursors]
**Learning:** Custom cursors that hide the native pointer (`cursor: none`) are purely decorative and provide no feedback for keyboard users. To make these "delight" features accessible, the cursor should visually track and snap to the center of focused elements during keyboard navigation.
**Action:** Always implement a `focusin` listener when using a custom cursor to reposition the cursor element over focused components, ensuring visual parity between mouse and keyboard interaction.
