## 2025-02-27 - Custom Cursor Keyboard Synchronization
**Learning:** When using a custom cursor (cursor: none), keyboard users lose visual continuity because the custom cursor stays at the last mouse position while the focus ring moves. Synchronizing the cursor's position with focused elements restores this continuity.
**Action:** Use 'focusin' and 'focusout' listeners on 'document' to track the bounding client rect of focused elements and move the custom cursor to their center.

## 2025-02-27 - Semantic Refactoring of Interactive Elements
**Learning:** Designers often use spans with 'cursor-pointer' for clickable elements, which are inaccessible to keyboard users and screen readers.
**Action:** Always refactor these to '<a>' or '<button>' tags and ensure they have 'focus-visible' styles that match their border-radius.
