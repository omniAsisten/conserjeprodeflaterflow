## 2025-05-15 - [Bridging Custom Cursors to Keyboard Focus]
**Learning:** Custom cursors (`cursor: none`) often break the visual connection for keyboard users. By listening to `focusin` events and snapping the cursor position to the center of the focused element, we create a unified interaction model that respects both input methods.
**Action:** Always sync custom cursor coordinates with `document.activeElement` on focus changes to ensure keyboard users receive the same high-fidelity visual feedback as mouse users.
