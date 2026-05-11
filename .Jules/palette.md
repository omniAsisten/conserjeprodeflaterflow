## 2024-05-11 - [Accessibility for Custom Cursors]
**Learning:** When using a custom cursor (`cursor: none`), visual focus indicators and a skip-to-content link become mandatory for accessibility. Bridging the mouse and keyboard interaction modes by snapping the custom cursor to focused elements creates a cohesive and inclusive experience.
**Action:** Always implement `focusin` listeners to update custom cursor coordinates and provide clear `:focus-visible` styles when building cursor-centric interfaces.
