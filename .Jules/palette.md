## 2025-02-16 - [Accessibility: Keyboard-Snapping Custom Cursor]
**Learning:** When using `cursor: none` to implement a custom cursor, keyboard users lose the visual feedback of where the 'pointer' is. Supplementing standard `focus-visible` styles with logic that snaps the custom cursor to the center of the focused element significantly improves visual continuity and accessibility for keyboard-only navigation.
**Action:** Always pair `cursor: none` with `focusin` listeners that move the custom visual cursor to the focused element's `getBoundingClientRect()` center.
