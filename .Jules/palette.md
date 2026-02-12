## 2025-05-15 - [Keyboard Focus for Custom Cursors]
**Learning:** When implementating a 'cursor: none' custom cursor, it is essential to pair mouse movement with 'focusin' and 'focusout' listeners. This ensures the visual indicator remains functional and delightful for keyboard-only users, preventing the "invisible focus" trap.
**Action:** Always include event delegation for focus events that update the custom cursor's coordinates to the center of the active element.
