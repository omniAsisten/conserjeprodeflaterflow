## 2026-06-14 - Magnetic Keyboard Focus
**Learning:** Custom cursors can feel "disconnected" for keyboard users if they remain static or follow a hidden mouse position during navigation. By "snapping" the custom cursor to the center of a focused element (via `getBoundingClientRect()` in a `focusin` listener), we create a bridge between mouse and keyboard interaction modes.
**Action:** Always sync custom cursor positions with keyboard focus events to ensure the visual pointer provides feedback even when the physical mouse isn't moving.
