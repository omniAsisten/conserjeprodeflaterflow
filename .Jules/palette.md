## 2025-05-15 - Enhancing Custom Cursor Inclusivity
**Learning:** Custom cursors that only follow mouse movement create a disconnected experience for keyboard users. By centering the cursor on focused elements, we bridge the gap between mouse and keyboard interaction.
**Action:** Always pair `mousemove` tracking with `focusin` listeners to move the custom cursor to the center of the active element. For elements that move during transitions (like skip links), update the cursor position within the `requestAnimationFrame` loop when the last input was via keyboard to ensure visual continuity.
