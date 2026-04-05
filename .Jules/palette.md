## 2025-05-15 - Keyboard-Aware Custom Cursors
**Learning:** When implementing a custom cursor (using `cursor: none`), visual focus indicators for keyboard users must be supplemented by moving the custom cursor to the focused element. This maintains visual continuity and ensures the "cursor" doesn't feel broken or stuck for users navigating via Tab.
**Action:** Always pair `mousemove` listeners with `focusin` and `focusout` listeners to toggle an `isKeyboard` flag and update the custom cursor's target coordinates to the center of the `document.activeElement`.
