## 2025-05-15 - Synchronized Custom Cursors for Keyboard Accessibility
**Learning:** Custom cursors (`cursor: none`) typically only track mouse movement, leaving keyboard users with only standard focus rings and no visual continuity with the "brand" interaction. Synchronizing the custom cursor's position with the center of focused elements via `focusin` events and `getBoundingClientRect()` preserves the intended UX for all users.
**Action:** When implementing custom cursors, always add global `focusin` listeners to update the cursor's coordinates to the focused element's center.
