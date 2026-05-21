## 2026-05-21 - [Custom Cursor Focus Snapping]
**Learning:** When using a custom cursor (`cursor: none`), users lose visual feedback during keyboard navigation. Syncing the custom cursor to `focusin` events by snapping its position to the focused element's center creates a seamless bridge between mouse and keyboard interaction modes, maintaining the "immersive" feel without sacrificing accessibility.
**Action:** Always implement a `focusin` listener to move and scale the custom cursor when a site hides the native system pointer.
