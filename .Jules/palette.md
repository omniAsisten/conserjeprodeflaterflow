## 2025-05-15 - Synchronizing Custom Cursors with Keyboard Focus
**Learning:** When using `cursor: none` and implementing a custom visual cursor, the visual indicator must track keyboard focus to maintain continuity for users who do not use a mouse. Simply relying on CSS `focus-visible` rings is often insufficient if the large, custom cursor remains static or invisible during keyboard navigation, creating a disjointed experience.
**Action:** Always implement `focusin` and `focusout` listeners that move and scale the custom cursor to the center of the focused element (calculated via `getBoundingClientRect`).

## 2025-05-15 - Refactoring Non-Semantic Interactive Elements
**Learning:** Using `span` or `div` for interactive elements (like buttons or links) requires manual restoration of tab indexing and ARIA roles. Refactoring these to semantic `<a>` or `<button>` tags is more robust. When doing so with Tailwind, `w-fit` is essential to ensure that `focus-visible` rings tightly wrap the content rather than expanding to the full width of a parent container.
**Action:** Prefer semantic tags and use `w-fit` to constrain focus indicators to the element's actual visual boundaries.
