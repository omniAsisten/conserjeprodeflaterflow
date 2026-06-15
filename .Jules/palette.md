## 2025-05-14 - Keyboard-aware custom cursor snapping
**Learning:** When using a custom cursor (cursor: none), keyboard focus indicators are critical; syncing the cursor to focus events via 'focusin' creates a bridge between mouse and keyboard interaction modes, ensuring the UX feels intentional rather than broken for keyboard users.
**Action:** Always include focus-event listeners to snap custom cursors to interactive elements when implementing pointer-replacement effects.
