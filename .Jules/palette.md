## 2025-05-15 - Synchronizing Custom Cursors with Keyboard Focus

**Learning:** When using a custom cursor (with `cursor: none`), keyboard users lose the visual continuity of the interface's "glow" or primary interaction indicator. Simply adding `focus-visible` rings is often insufficient for a "premium" feel if the custom cursor remains static or hidden.

**Action:** Always pair mouse movement logic with `focusin` and `focusout` listeners. Use `getBoundingClientRect()` to calculate the center of the focused element and transition the custom cursor to that position. This bridges the gap between mouse and keyboard UX, ensuring the interface feels "alive" regardless of input method.
