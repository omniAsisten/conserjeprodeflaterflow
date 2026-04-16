## 2026-04-16 - Accessible Custom Cursors
**Learning:** Custom cursors that use `cursor: none` can make keyboard navigation difficult if the cursor doesn't follow the focused element. Using a `focusin` listener to "snap" the custom cursor to interactive elements ensures keyboard users have visual feedback.
**Action:** When implementing custom cursors, always add a global `focusin` listener to update the cursor position based on `activeElement.getBoundingClientRect()` and use smooth easing for the transition.

## 2026-04-16 - Performance in Custom Cursors
**Learning:** Calling `getBoundingClientRect()` inside a `requestAnimationFrame` loop for custom cursor positioning causes layout thrashing and performance degradation.
**Action:** Calculate and cache target coordinates during interaction events (like `focusin` or `mousemove`) and only use the cached values inside the animation loop.
