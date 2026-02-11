## 2025-05-15 - [Custom Cursor & Keyboard Focus]
**Learning:** When using a custom cursor (`cursor: none`), the interface becomes inaccessible to keyboard users unless the visual cursor also tracks focus events. Default browser focus indicators are often hidden or overshadowed by custom cursor logic.
**Action:** Always pair mouse movement logic with `focusin`/`focusout` listeners to ensure the visual cursor tracks keyboard focus, and ensure `focus-visible` styles provide high-contrast feedback that complements the custom cursor.
