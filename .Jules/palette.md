## 2026-02-25 - Keyboard-aware custom cursor
**Learning:** When using a custom cursor with `cursor: none`, keyboard focus indicators (like focus rings) are visually detached from the "main" cursor. Moving the custom cursor to the focused element's position creates a more cohesive and accessible experience.
**Action:** Always implement `focusin` and `focusout` listeners to move custom cursors to focused elements, ensuring visual continuity for keyboard users.
