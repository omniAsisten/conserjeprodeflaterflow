## 2025-05-15 - [Keyboard-Aware Custom Cursor]
**Learning:** When using a custom cursor (`cursor: none`), keyboard users lose a significant visual feedback mechanism if the cursor only follows the mouse.
**Action:** Implement a dual-mode cursor that snaps to the center of the `document.activeElement` during keyboard navigation (detected via `focusin` and `isKeyboard` flag) to provide a unified visual experience for all users.

## 2025-05-15 - [A11y for Decorative Icons]
**Learning:** Decorative icons in a high-contrast, neon-themed interface can create significant noise for screen readers if not properly hidden.
**Action:** Always apply `aria-hidden="true"` to `<i>` tags used for Lucide icons and to the custom cursor element itself to ensure a clean assistive technology experience.
