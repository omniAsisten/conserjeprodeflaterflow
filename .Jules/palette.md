## 2025-05-14 - Custom Cursor Keyboard Snapping
**Learning:** For sites using 'cursor: none' and a custom cursor element, keyboard accessibility is severely impaired because the custom cursor usually only follows mousemove. Snapping the custom cursor to the center of elements on 'focusin' creates a bridge between interaction modes and provides delightful feedback for keyboard users.
**Action:** Always synchronize custom cursor position with 'focusin' events by calculating the target element's center via 'getBoundingClientRect()'.
