## 2025-05-15 - Synchronizing Custom Cursors with Keyboard Focus
**Learning:** When using a custom cursor (cursor: none), the gap between mouse and keyboard interaction modes can feel jarring. Syncing the cursor to focus events via 'focusin' creates a cohesive experience for all users. However, state management is critical: inline styles applied during focus (like transparency or borders) must be explicitly reset in the 'mousemove' listener to prevent visual "stickiness" when the user returns to mouse navigation.

**Action:** Always implement a robust reset in the 'mousemove' listener (isKeyboard = false, reset inline styles) and use delegation (e.g., e.target.closest()) to re-evaluate hover states dynamically during mode transitions.
