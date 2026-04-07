## 2025-05-14 - Accessible Custom Cursors
**Learning:** When implementing a custom cursor (using `cursor: none`), keyboard navigation becomes invisible unless the cursor is programmatically moved to the focused element. Using `focusin` to snap the cursor to interactive elements (`<a>`, `<button>`) ensures visual continuity for keyboard users.
**Action:** Always pair `mousemove` listeners with `focusin` listeners when using custom cursors to maintain accessibility.
