## 2026-04-12 - Keyboard Focus and Custom Cursors
**Learning:** In interfaces using `cursor: none`, keyboard users lose visual feedback if the custom cursor doesn't track focus. Additionally, standard focus rings often clash with specialized designs if not globally managed.
**Action:** Always implement a `focusin` listener to snap the custom cursor to focused elements and define a global `:focus-visible` style that respects the design system's geometry (e.g., matching border-radii).
