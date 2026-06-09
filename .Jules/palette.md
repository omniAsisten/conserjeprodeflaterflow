## 2026-06-09 - Robust Custom Cursor State Management
**Learning:** When implementing custom cursors that react to both mouse and keyboard focus, individual 'mouseenter'/'mouseleave' listeners can lead to visual 'stickiness' and state leaks, especially when switching interaction modes.
**Action:** Use a consolidated visual update function and event delegation at the document level ('mousemove', 'focusin') to ensure the cursor's state (e.g., scale, border, background) is always in sync with the current active element and interaction mode.
