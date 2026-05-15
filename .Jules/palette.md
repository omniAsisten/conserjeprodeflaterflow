## 2026-05-15 - [Keyboard-Aware Custom Cursors]
**Learning:** Custom cursors (`cursor: none`) create a disconnect for keyboard users. By using a `focusin` listener to snap the custom cursor to the center of focused elements, we bridge the gap between mouse-driven aesthetics and keyboard accessibility.
**Action:** Always implement focus-snapping logic when using custom cursors to ensure the visual indicator follows the user's focus.
