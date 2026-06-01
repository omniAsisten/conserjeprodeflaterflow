## 2026-06-01 - Synchronizing Custom Cursors with Keyboard Focus

**Learning:** Sites using custom cursors (often via `cursor: none`) frequently break accessibility for keyboard users by hiding the system cursor and failing to provide an alternative visual indicator. Syncing the custom cursor to `focusin` events creates a bridge between interaction modes, providing high-quality visual feedback that delights both mouse and keyboard users.

**Action:** When implementing a custom cursor, always add a `focusin` listener to "snap" the cursor to focused elements. Ensure you manage an `isKeyboard` flag to correctly reset cursor styles and re-evaluate hover states when transitioning back to `mousemove`.
