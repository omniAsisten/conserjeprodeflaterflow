## 2025-05-15 - Accessible Custom Cursors
**Learning:** When using `cursor: none`, default focus indicators are often hidden or insufficient. A custom cursor must explicitly track keyboard focus (using `focusin`) to provide visual continuity for keyboard users.
**Action:** Always implement a `focusin` listener to center the custom cursor on focused elements and ensure high-contrast global focus-visible styles exist.
