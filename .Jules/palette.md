## 2025-05-15 - Accessible Custom Cursors
**Learning:** Custom mouse-driven cursors often break keyboard accessibility by failing to follow focus. By using `focusin` and `focusout` listeners combined with `getBoundingClientRect()`, we can snap the cursor to the center of interactive elements, restoring the visual experience for keyboard users.
**Action:** Always pair custom cursor mouse logic with focus event listeners and ensuring interactive elements have semantic tags and visible focus states.
