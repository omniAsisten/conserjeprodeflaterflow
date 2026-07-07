## 2026-07-07 - Accessible Custom Cursors
**Learning:** Using `cursor: none` for aesthetic custom cursor effects completely hides the visual interaction point for keyboard users. This breaks the expectation of where the "focus" is, especially if the custom cursor doesn't follow the focus ring.
**Action:** Always implement a `focusin` listener that "snaps" the custom cursor to the center of the currently focused interactive element. This maintains the visual continuity of the custom cursor for all users, regardless of input method.
