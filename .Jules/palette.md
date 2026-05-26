## 2026-05-26 - Syncing Custom Cursors with Keyboard Focus
**Learning:** In interfaces where the system cursor is hidden (`cursor: none`), keyboard users lose the visual landmark usually provided by the mouse. Syncing the custom cursor element to the `focusin` event ensures that the "visual pointer" follows the user's focus, maintaining design consistency across input methods.
**Action:** When implementing custom cursors, always add a `focusin` listener on the document to snap the cursor position to the `getBoundingClientRect()` of the focused element.
