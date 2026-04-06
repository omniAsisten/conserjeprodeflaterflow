## 2025-05-15 - Custom Cursor Focus Synchronization
**Learning:** In applications with a 'cursor: none' custom cursor, keyboard users lose the visual continuity of the interface. Tracking 'focusin' events to center the custom cursor on the active element restores this visual harmony and ensures accessibility features don't feel like an afterthought.
**Action:** Always pair mousemove listeners with focusin/focusout listeners when implementing custom cursors. Use getBoundingClientRect to precisely center the cursor on focused elements.
