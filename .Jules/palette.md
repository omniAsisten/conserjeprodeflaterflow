## 2026-04-09 - [Keyboard Tracking Custom Cursor]
**Learning:** When a custom cursor is active (cursor: none), keyboard focus indicators should be supplemented by moving the custom cursor to the focused element's position (calculated via getBoundingClientRect) to maintain visual continuity for users.
**Action:** Implement focusin listeners to update target coordinates for the custom cursor's easing loop when navigating via keyboard.

## 2026-04-09 - [Accessible Brand Logos]
**Learning:** For brand marks or logos that only contain icons in this Spanish-language application, apply role="img" and aria-label="Logotipo" to the container element and aria-hidden="true" to the inner icon to ensure correct screen reader behavior.
**Action:** Use role="img" with descriptive labels for icon-only brand elements.
