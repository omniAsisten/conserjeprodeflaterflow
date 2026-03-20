## 2025-05-15 - [Accessibility & Keyboard Navigation]
**Learning:** Custom cursors can isolate keyboard users if they don't visually track focus, and non-semantic interactive elements like clickable spans break screen reader expectations.
**Action:** Always sync custom cursors with 'focusin' events and refactor non-semantic interactive elements to <button> or <a> with proper 'focus-visible' rings that match the element's geometry.
