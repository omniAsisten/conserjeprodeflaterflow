## 2025-05-14 - Keyboard-Responsive Custom Cursors

**Learning:** When using `cursor: none` to implement a custom visual cursor, the interface becomes unusable for keyboard users if the visual cursor only tracks mouse movement. Keyboard focus indicators (like `focus-visible` rings) should be supplemented by moving the custom cursor to the focused element's position.

**Action:** Always pair mouse movement logic with `focusin`/`focusout` listeners to ensure the visual cursor tracks keyboard focus, providing a consistent experience for all navigation methods.
