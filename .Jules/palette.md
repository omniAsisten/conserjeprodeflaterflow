## 2025-05-14 - Custom Cursor & Keyboard Focus Sync
**Learning:** In applications using custom JavaScript-driven cursors with `cursor: none`, the visual cursor effectively disappears for keyboard users unless explicitly synchronized with focus events. This breaks the "immersive" experience and can be disorienting.
**Action:** Always implement `focusin` and `focusout` event listeners alongside `mousemove` to programmatically move the custom cursor to the center of focused elements (`getBoundingClientRect()`). This ensures visual feedback parity between mouse and keyboard users.
