## 2026-05-02 - [Custom Cursor Keyboard Synchronization]
**Learning:** Sites using `cursor: none` with a custom cursor element often feel broken for keyboard users because the visual focus indicator (the cursor) doesn't follow the focus point.
**Action:** Always implement a `focusin` listener to snap the custom cursor to the center of the focused element when navigating via keyboard, and reset this state on `mousemove`.
