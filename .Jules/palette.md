## 2026-05-30 - Focus-Synced Custom Cursors
**Learning:** When using a custom cursor (`cursor: none`), keyboard focus indicators are critical; syncing the cursor to focus events via 'focusin' creates a bridge between mouse and keyboard interaction modes, making the experience feel intentional for all users.
**Action:** Always implement `focusin` listeners when using custom cursor logic to snap the cursor position and update its visual state (scale, border) to match the focused element.
