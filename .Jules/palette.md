## 2025-05-14 - Bridging Custom Cursors and Keyboard Focus
**Learning:** Custom cursors that rely solely on mouse coordinates create a "hidden" or disconnected experience for keyboard users. By hooking into the `focusin` event, the custom cursor can be programmatically "snapped" to focused elements, providing consistent visual feedback across all input methods.
**Action:** When implementing custom cursor logic, always include a global `focusin` listener to move the cursor to the center of the focused element and trigger hover-like visual states.
