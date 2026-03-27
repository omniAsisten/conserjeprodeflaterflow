## 2025-05-15 - Synchronizing Custom Cursors with Keyboard Focus

**Learning:** When implementing a custom cursor (`cursor: none`), visual continuity for keyboard users is often lost because the custom cursor only tracks mouse coordinates. This creates a "phantom focus" where the browser's native outline appears but the user's primary visual indicator (the custom cursor) remains static.

**Action:** Always implement a global `focusin` listener that updates the custom cursor's position to the center of the active element (calculated via `getBoundingClientRect()`). Use an `isKeyboard` flag that is set on `focusin` and cleared on `mousemove` to prevent conflicts between the two input methods.
