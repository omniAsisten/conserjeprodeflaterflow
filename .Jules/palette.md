## 2026-05-28 - Bridging Custom Cursor and Keyboard Focus
**Learning:** When using a custom cursor (cursor: none), it often feels disconnected from keyboard navigation. Syncing the cursor position to focused elements via 'focusin' and applying a distinct 'keyboard mode' scale/style creates a more cohesive and accessible experience.
**Action:** Always listen for 'focusin' events when implementing custom cursor logic to snap the cursor to interactive elements, and ensure a 'mousemove' listener can gracefully reset the state when the user switches back to the mouse.
