## 2026-05-25 - Syncing Custom Cursors with Keyboard Focus
**Learning:** When using a custom cursor (cursor: none), keyboard focus indicators are critical; syncing the cursor to focus events via 'focusin' creates a bridge between mouse and keyboard interaction modes.
**Action:** Always implement a focus listener that snaps the custom cursor to the active element when using 'cursor: none'.
