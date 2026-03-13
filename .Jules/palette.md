## 2025-05-15 - Enhancing Custom Cursor Accessibility

**Learning:** When using a custom `cursor: none` experience, keyboard users lose the visual "connection" between the cursor and the focused element, which can be disorienting. Supplementing standard focus rings with cursor tracking creates a more cohesive and immersive experience.

**Action:** Always pair `cursor: none` logic with `focusin` and `focusout` event listeners to move the visual cursor to the focused element's position, ensuring visual continuity across all input methods.
