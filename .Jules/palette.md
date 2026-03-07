## 2025-05-15 - Synchronized Custom Cursor for Keyboard Focus
**Learning:** When using a custom `cursor: none` implementation, keyboard users lose the visual feedback typically provided by the mouse. Simply adding `focus-visible` rings is often insufficient to maintain the "premium" feel of the UI for non-mouse users.
**Action:** Always pair mouse movement logic with `focusin`/`focusout` listeners that move the custom cursor to the center of the focused element using `getBoundingClientRect()`. This ensures visual continuity and accessibility across all input methods.
