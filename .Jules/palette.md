## 2025-05-14 - Snapping Custom Cursor to Keyboard Focus
**Learning:** In interfaces with custom cursors (`cursor: none`), keyboard navigation can feel disconnected. Snapping the custom cursor to the center of the focused element (`getBoundingClientRect`) during `focusin` events maintains visual continuity for all users.
**Action:** Pair custom mouse cursor logic with focusin/focusout listeners to ensure the visual cursor tracks keyboard focus.

## 2025-05-14 - Semantic Refactoring and Focus Rings
**Learning:** When refactoring non-semantic elements (like `span` with `cursor-pointer`) to semantic ones (like `a` or `button`), Tailwind's default block behavior might cause focus rings to expand to the container width.
**Action:** Use `w-fit` on refactored interactive elements to ensure focus-visible rings tightly wrap the content.
