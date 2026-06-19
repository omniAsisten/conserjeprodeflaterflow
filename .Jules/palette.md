## 2026-06-19 - Enhancing keyboard navigation with custom cursor snapping
**Learning:** When using a custom cursor (`cursor: none`), keyboard navigation can feel disconnected if the custom cursor stays at the last mouse position. Snapping the custom cursor to the center of the focused element (`focusin` event) creates a cohesive bridge between mouse and keyboard interaction modes, making the "fancy" UI element accessible and intuitive.
**Action:** Always sync custom cursor positions with `focusin` events on interactive elements to ensure visual focus and the custom cursor are aligned.
