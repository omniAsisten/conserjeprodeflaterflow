## 2025-05-15 - Synchronizing Custom Cursors with Keyboard Focus
**Learning:** When using a custom cursor that hides the native pointer, keyboard users lose the visual feedback that the "cursor" is interacting with the page. Synchronizing the custom cursor's position with the `activeElement` during `focusin` events significantly improves the perceived continuity of the interface for accessibility.
**Action:** Always implement `focusin`/`focusout` listeners to update custom cursor coordinates (centerX, centerY) when an interactive element receives focus.

## 2025-05-15 - 'Skip to Content' Implementation with Tailwind
**Learning:** To make a skip link functional with Tailwind, it needs `sr-only focus:not-sr-only` and high-contrast positioning. Additionally, the target container needs `tabindex="-1"` and `outline-none` to be programmatically focusable without a default browser ring.
**Action:** Use the pattern `<a href="#content" class="sr-only focus:not-sr-only ...">` and `<main id="content" tabindex="-1" class="outline-none">`.
