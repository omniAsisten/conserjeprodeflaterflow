## 2026-05-31 - Keyboard-Syncing Custom Cursor
**Learning:** When using a custom cursor (`cursor: none`), keyboard users lose the visual reference of where their "pointer" is. Syncing the custom cursor's position to the center of focused elements via a global `focusin` listener creates a bridge between mouse and keyboard interaction modes, making the interface feel cohesive and accessible.
**Action:** Always implement `focusin` listeners to snap custom cursors to interactive elements when the user switches to keyboard navigation.
