## 2026-07-02 - Bridging Custom Cursors and Keyboard Focus
**Learning:** Custom cursors (especially those that hide the system pointer) create a major accessibility gap for keyboard users who lose the visual "magic" of the interaction. By syncing the custom cursor to `focusin` events, we can provide the same delightful "snapping" and scaling effects to keyboard users, making the navigation feel as premium as the mouse experience.
**Action:** Always include `focusin` and `focusout` listeners when implementing custom cursor hover logic to ensure interaction parity.
