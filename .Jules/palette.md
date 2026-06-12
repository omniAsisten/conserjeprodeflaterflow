## 2026-06-12 - Syncing Custom Cursors with Keyboard Focus
**Learning:** Custom 'cursor: none' interfaces often break for keyboard users because focus indicators are lost or the custom cursor stays static. Syncing the cursor to the center of focused elements via 'focusin' creates a cohesive interaction model that respects both input methods.
**Action:** Always include 'focusin' listeners to snap custom cursors to interactive elements and use event delegation for hover states to keep the logic performant and dynamic.
