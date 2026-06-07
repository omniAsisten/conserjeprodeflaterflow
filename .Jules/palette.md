## 2026-06-07 - Enhanced Keyboard Focus with Custom Cursors
**Learning:** Custom cursors often create a "mouse-only" feel. Syncing the cursor position to focused elements via 'focusin' and providing explicit :focus-visible styles bridges the gap between mouse and keyboard interaction, making the interface feel premium for all users.
**Action:** When implementing custom cursor logic, always include a focus listener to "snap" the cursor to interactive elements and ensure global focus-visible styles are themed to match the cursor's aesthetic.
