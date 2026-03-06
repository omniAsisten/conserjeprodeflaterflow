## 2025-05-14 - [Keyboard-Accessible Custom Cursors]
**Learning:** When using `cursor: none` with a custom visual cursor, mouse users get a clear interaction model, but keyboard users often lose the "custom" experience. Supplementing focus-visible styles by programmatically moving the custom cursor to the focused element's position (`getBoundingClientRect`) creates a unified and "delightful" experience for all users.
**Action:** Always pair mousemove listeners with `focusin`/`focusout` listeners when implementing custom cursors to maintain visual continuity for keyboard navigation.

## 2025-05-14 - [Refactoring to Semantic Interactive Elements]
**Learning:** When converting non-semantic elements (like `span`) to semantic ones (like `button`) in a flex/grid layout, the new element might default to full width, causing `focus-visible` rings to look disjointed.
**Action:** Apply Tailwind's `w-fit` to refactored buttons to ensure the focus ring tightly wraps the content, maintaining the intended visual geometry.
