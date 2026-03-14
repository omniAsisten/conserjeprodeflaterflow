## 2026-03-14 - Keyboard-Custom Cursor Sync
**Learning:** When a custom cursor is implemented (cursor: none), keyboard navigation can feel disconnected from the visual language of the site. By tracking `focusin` events on interactive elements and moving the custom cursor to their center, we provide keyboard users with the same "delight" and visual feedback as mouse users.
**Action:** Always pair custom mouse-tracking cursors with `focusin`/`focusout` listeners to ensure the visual cursor tracks keyboard focus.

## 2026-03-14 - Semantic Interactive Wrappers
**Learning:** Using `<span>` with `cursor-pointer` for interactive elements is an accessibility anti-pattern that excludes keyboard users. Even when styled as a link or button, it lacks the default tab-index and role.
**Action:** Always use semantic `<a>` or `<button>` tags. When refactoring from non-semantic tags, ensure `w-fit` is used with Tailwind focus rings to wrap the content correctly.
