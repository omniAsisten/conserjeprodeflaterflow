## 2025-05-14 - Custom Cursor Keyboard Accessibility
**Learning:** Using `cursor: none` for custom cursor effects completely hides the interaction point for keyboard users, making the interface unusable even if tab order is correct.
**Action:** Implement a `focusin` event listener to "snap" the custom cursor to the center of the focused element and apply high-visibility `:focus-visible` rings to provide clear visual feedback.
