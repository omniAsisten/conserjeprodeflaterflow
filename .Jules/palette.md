## 2025-05-14 - Custom Cursor Keyboard Accessibility
**Learning:** In interfaces that hide the default browser cursor (`cursor: none`), visual focus indicators (rings) are often insufficient on their own if a prominent custom cursor exists. Keyboard users benefit from the custom cursor following the focus to the active element.
**Action:** When implementing custom cursors, always add `focusin` and `focusout` event listeners to update the cursor's position and state based on the focused element's bounding box.
