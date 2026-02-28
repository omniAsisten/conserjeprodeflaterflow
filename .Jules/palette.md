# Palette's Journal - Critical UX/Accessibility Learnings

## 2025-05-15 - Synchronizing Custom Cursors with Keyboard Focus
**Learning:** When using `cursor: none` and a custom div-based cursor, keyboard users lose their primary visual indicator if the cursor remains at the last mouse position. Native focus rings are helpful, but maintaining the "magnetic" or "follower" effect for focused elements provides a more cohesive and accessible experience.
**Action:** Use `focusin` and `focusout` listeners to programmatically move the custom cursor to the center of the focused element using `getBoundingClientRect()`, and apply the same "hover" transformations used for mouse interactions.

## 2025-05-15 - Semantic Refactoring for Focus Management
**Learning:** Using `<span>` with `cursor-pointer` for call-to-action elements breaks keyboard navigation and screen reader expectations. Refactoring to `<a>` or `<button>` is essential, but requires careful attention to Tailwind's `w-fit` or `inline-block` to ensure `focus-visible` rings wrap the content tightly rather than the full container width.
**Action:** Always prefer semantic elements for interactive components. If a component must look like a link but act like a button, use `<a role="button" href="#">` and apply `w-fit` to contain the focus ring.
