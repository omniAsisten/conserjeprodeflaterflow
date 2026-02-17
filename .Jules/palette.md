## 2025-05-15 - [Keyboard Continuity with Custom Cursors]
**Learning:** When using custom cursors (`cursor: none`), keyboard focus indicators should be supplemented by moving the custom cursor to the focused element's position. This ensures visual continuity for keyboard users who might otherwise lose track of their "virtual" pointer.
**Action:** Always pair `mousemove` logic with `focusin`/`focusout` listeners when implementing custom visual cursors. Add high-contrast `focus-visible` rings that match the site's aesthetic to anchor the visual cursor.
