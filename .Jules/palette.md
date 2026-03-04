## 2025-05-14 - Keyboard Continuity for Custom Cursors
**Learning:** When implementing a custom cursor (using `cursor: none`), keyboard users lose the visual "pointer" they expect. Moving the custom cursor to the center of the focused element (`focusin` event) bridges the gap between mouse and keyboard experiences.
**Action:** Always pair mouse movement logic with focusin/focusout listeners to ensure the visual cursor tracks keyboard focus.

## 2025-05-14 - Semantic Refactoring and Focus Rings
**Learning:** Refactoring non-semantic elements (like `span`) to semantic ones (like `a`) in a Tailwind project requires careful handling of width. Default block/flex behavior might make the focus ring too wide.
**Action:** Apply `w-fit` to refactored inline-interactive elements to ensure focus-visible rings tightly wrap the content.
