## 2026-04-04 - Hybrid Cursor Synchronization
**Learning:** When using a custom cursor (`cursor: none`), keyboard users lose the visual delight and feedback provided by the pointer tracking. Implementing `focusin` listeners to "snap" the custom cursor to the active element restores this continuity.
**Action:** Always pair `mousemove` tracking with `focusin` positioning for custom cursors. Use a flag (`isKeyboard`) to toggle between tracking the mouse and snapping to `getBoundingClientRect()` of the `document.activeElement`.

## 2026-04-04 - Skip Link Target Readiness
**Learning:** A "Skip to content" link requires the target container to be programmatically focusable to ensure the focus move is captured by all browsers and screen readers.
**Action:** Add `tabindex="-1"` and `outline-none` to the target `<main>` or container element when implementing skip links.
