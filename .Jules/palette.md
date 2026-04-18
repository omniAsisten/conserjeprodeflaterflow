## 2025-05-15 - Enhancing Keyboard Accessibility with Custom Cursors

**Learning:** In applications using a custom cursor (`cursor: none`), visual focus indicators (like `focus-visible:ring`) and a 'Skip to content' link are essential as the pointer provides no feedback for keyboard interaction. Furthermore, a custom cursor should visually track keyboard focus to maintain a high-quality experience for all users.

**Action:**
1. Implement a 'Skip to content' link as the first focusable element.
2. Add a `focusin` listener to position the custom cursor at the center of focused elements.
3. Reset keyboard mode in the `mousemove` listener to ensure a seamless transition between input methods.
4. Distinguish 'focus' vs 'hover' states visually (e.g., border-only vs solid background).
5. Ensure the skip link target has `tabindex="-1"` and `outline-none` for correct programmatic focus.
