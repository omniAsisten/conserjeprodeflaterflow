## 2025-05-15 - Custom Cursor Keyboard Accessibility
**Learning:** When implementing a custom visual cursor (using `cursor: none` on the body), keyboard users lose the visual indication of where they are if the custom cursor only tracks mouse movement. To fix this, the custom cursor should also respond to `focusin` and `focusout` events.
**Action:** Always pair mouse movement logic with `focusin` listeners to center the custom cursor on the focused element, and use `focusout` to return it to a default state or follow the mouse again.
