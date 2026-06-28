## 2026-06-28 - [Keyboard-Aware Custom Cursors]
**Learning:** In interfaces using 'cursor: none', keyboard focus indicators must be explicitly synced with the custom cursor position to maintain visual continuity and accessibility for keyboard users.
**Action:** Implement 'focusin' listeners that calculate the center of the focused element and 'snap' the custom cursor variables (mouseX, mouseY) to those coordinates.

## 2026-06-28 - [Progressive Cursor Hiding]
**Learning:** Hiding the system cursor via inline styles on 'body' can break the UI if JavaScript fails to load or execute.
**Action:** Apply 'cursor: none' only via a CSS class (e.g., '.custom-cursor-active') added to the 'body' by JavaScript after the custom cursor logic is initialized.

## 2026-06-28 - [Hardware Acceleration for Custom Cursors]
**Learning:** Using 'translate3d(x, y, 0)' instead of 'translate(x, y)' for custom cursor positioning within 'requestAnimationFrame' ensures hardware acceleration, maintaining 60fps performance and reducing input lag.
**Action:** Always prefer 'translate3d' for high-frequency DOM updates like custom cursors.
