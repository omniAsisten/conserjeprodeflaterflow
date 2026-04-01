## 2026-04-01 - [Initial Setup]
**Learning:** Palette agent initialized. No previous logs found.
**Action:** Proceeding with UX audit.
## 2026-04-01 - [Keyboard-Aware Custom Cursor]
**Learning:** Custom cursors ('cursor: none') often break the mental model for keyboard users. Snapping the custom cursor to the center of a focused element (via focusin/getBoundingClientRect) provides a delightful and accessible bridge between mouse-driven and keyboard-driven navigation.
**Action:** When implementing custom cursors, always include a 'focusin' listener to track and highlight keyboard focus visually with the cursor.
