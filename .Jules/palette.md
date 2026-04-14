## 2026-04-14 - Custom Cursor Keyboard Accessibility
**Learning:** Custom cursors that only track mouse movement feel broken for keyboard users. Snapping the cursor to the focused element's center provides visual continuity and delight.
**Action:** When implementing custom cursors, always add a focusin listener to snap the cursor to interactive elements and visually indicate focus.

## 2026-04-14 - Global Focus Indicators with Custom Cursors
**Learning:** In "cursor: none" interfaces, default browser focus rings might be subtle or hidden. A high-contrast, themed global focus-visible style is essential for accessibility.
**Action:** Use a global :focus-visible style with a themed ring and offset to ensure clear visibility for keyboard users.
