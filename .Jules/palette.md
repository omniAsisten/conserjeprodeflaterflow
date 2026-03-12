## 2026-03-12 - Keyboard-Accessible Custom Cursors
**Learning:** In applications using a custom cursor (`cursor: none`), keyboard users lose the visual continuity that mouse users experience. Simply adding focus rings is insufficient if the visual "hero" of the interaction (the custom cursor) remains stationary or disappears.
**Action:** Always implement `focusin` and `focusout` listeners that move the custom cursor to the center of the focused element using `getBoundingClientRect()`. This bridges the gap between mouse-driven "delight" and keyboard-driven "accessibility".
