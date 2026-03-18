## 2025-05-15 - [Accessible Keyboard Focus & Semantic Links]
**Learning:** For interactive custom cursor components, simply tracking mouse movement is insufficient for accessibility. Adding `focusin` and `focusout` listeners to track keyboard focus on semantic `<a>` and `<button>` elements ensures a cohesive and inclusive experience.
**Action:** When implementing custom cursors, always pair `mousemove` with `focusin` and `focusout` listeners. Ensure all clickable elements use semantic tags and provide `focus-visible` ring indicators.
