## 2026-06-11 - Keyboard-Aware Custom Cursor Snapping
**Learning:** When using a custom cursor (via `cursor: none`), keyboard accessibility is severely impacted as users lose their visual point of reference. Implementing `focusin` listeners to "snap" the custom cursor to the center of focused interactive elements restores this visual feedback loop.
**Action:** Always sync custom cursor positions to `focusin` events on interactive elements and use event delegation (`e.target.closest()`) for both hover and focus states to ensure consistent and performant visual feedback.
