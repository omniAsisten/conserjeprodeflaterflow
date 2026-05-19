## 2026-05-19 - Custom Cursor Focus Synchronization
**Learning:** When using a custom cursor (cursor: none), keyboard focus indicators are critical; syncing the cursor to focus events creates a bridge between mouse and keyboard interaction modes, ensuring the custom cursor doesn't feel "stuck" or disconnected from the current user interaction.
**Action:** Always implement a `focusin` listener that snaps the custom cursor to the center of the focused element when `cursor: none` is active.
