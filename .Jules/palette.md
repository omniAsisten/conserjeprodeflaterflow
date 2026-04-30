## 2025-05-15 - Cursor-to-Focus Synchronization
**Learning:** In interfaces with a custom cursor (`cursor: none`), keyboard users lose the visual feedback of the pointer. Snapping the custom cursor to focused elements and providing distinct `:focus-visible` styles creates a bridge between mouse and keyboard interaction modes, making the experience more intuitive and accessible.
**Action:** Always implement `focusin` listeners to sync custom cursor positions with keyboard focus and define global high-contrast focus rings that match the design system's aesthetic.
