## 2025-05-15 - [Unified Cursor & Keyboard Focus]
**Learning:** When using a custom cursor (`cursor: none`), it's essential to mirror keyboard focus events by moving the custom cursor to the focused element's position. This ensures visual continuity for keyboard users and avoids a "broken" feel where the interaction model only accounts for mouse movement.
**Action:** Always pair mouse movement logic with focusin/focusout listeners to ensure the visual cursor tracks keyboard focus.
