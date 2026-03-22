## 2025-05-14 - Inclusive Custom Cursors
**Learning:** Custom cursors (implemented via `cursor: none`) are often only designed for mouse users, leaving keyboard users with an inconsistent experience where the decorative cursor remains static while focus moves.
**Action:** Always pair mouse movement logic with `focusin` and `focusout` listeners to move the custom cursor to the center of the focused element (`getBoundingClientRect()`), ensuring visual continuity for all users.

## 2025-05-14 - Semantic Interactive Elements
**Learning:** Using `<span>` with `cursor-pointer` for interactive elements (like "Explorar soluciones") prevents keyboard accessibility and breaks the expected document outline for screen readers.
**Action:** Always use semantic `<a>` or `<button>` tags. If using Tailwind, apply `w-fit` to these elements so that `focus-visible` rings tightly wrap the content instead of stretching to full width.
