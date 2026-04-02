## 2025-05-15 - [Smooth Custom Cursor & Keyboard Sync]
**Learning:** When using a `cursor: none` custom cursor, keyboard focus becomes invisible unless the cursor explicitly tracks the focused element. Using `requestAnimationFrame` with a 0.15 easing factor creates a high-end "luxury" feel compared to CSS transitions.
**Action:** Always pair `mousemove` with `focusin` listeners to move the custom cursor to the center of interactive elements during keyboard navigation.
