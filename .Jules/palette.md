## 2025-05-15 - Dual-Mode Keyboard-Snapping Custom Cursor
**Learning:** In interfaces where the native cursor is hidden (`cursor: none`), visual continuity for keyboard users can be maintained by "snapping" the custom cursor to the center of the focused element. This provides a clear second focus indicator that aligns with the app's custom aesthetic.
**Action:** Implement a `focusin` listener that sets an `isKeyboard` flag and updates cursor coordinates using `getBoundingClientRect()` of the focused element. Ensure `mousemove` resets this flag.
