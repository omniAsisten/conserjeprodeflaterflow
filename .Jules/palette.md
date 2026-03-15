## 2025-05-14 - Synchronizing Custom Cursors with Keyboard Focus

**Learning:** When using a custom cursor (`cursor: none`), keyboard users lose the visual delight and feedback provided to mouse users unless the cursor is explicitly moved to track focus events. Simply relying on the default focus ring is insufficient for a cohesive high-end UX.

**Action:** Always implement `focusin` listeners that move the custom cursor to the center of the focused element using `getBoundingClientRect()`, and apply the same "hover" scaling/styling to the cursor during focus to maintain visual continuity across all input methods.
