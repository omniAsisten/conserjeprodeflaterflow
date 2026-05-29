## 2025-05-14 - Keyboard-snapping Custom Cursor
**Learning:** When using a custom cursor (`cursor: none`), keyboard users lose the visual 'pointer' feedback. Syncing the custom cursor to focus events (`focusin`) bridges this gap, making the 'fancy' UI accessible and intuitive for all input methods.
**Action:** Always implement a `focusin` listener to move custom cursors to the active element when building cursor-heavy interfaces.
