## 2026-06-22 - Cursor Snapping for Keyboard Focus
**Learning:** In interfaces using a custom cursor (`cursor: none`), keyboard users can feel disconnected from the "active" visual state of the UI. Syncing the custom cursor's position to the center of a focused element via `focusin` events creates a cohesive experience that bridges mouse and keyboard interaction modes.
**Action:** Use `focusin` event delegation to update custom cursor coordinates (`mouseX`, `mouseY`) when tabbing through interactive elements.

## 2026-06-22 - Skip Link Target Management
**Learning:** When implementing a 'Skip to Content' link, the target container (e.g., `<main>`) must have `tabindex="-1"` to be programmatically focusable across all browsers. Adding `outline-none` prevents an unwanted focus ring around the entire main container while allowing subsequent keyboard navigation to start from within it.
**Action:** Always pair skip link targets with `tabindex="-1"` and `outline-none` to ensure clean and functional focus redirection.
