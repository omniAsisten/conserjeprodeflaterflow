## 2025-05-14 - Keyboard-Synced Custom Cursors
**Learning:** Custom cursors implemented with `cursor: none` are completely invisible to keyboard users unless explicitly handled. Standard `mousemove` listeners only track the pointer, leaving keyboard navigators without a visual indicator of their focus position if the default browser cursor is hidden.
**Action:** Always pair `cursor: none` logic with `focusin` and `focusout` listeners that move the custom cursor to the center of the focused element's bounding box.
