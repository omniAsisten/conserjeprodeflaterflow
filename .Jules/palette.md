## 2026-02-08 - [Custom Cursor & Keyboard Focus Sync]
**Learning:** When implementing custom cursors that replace the system cursor (`cursor: none`), keyboard users lose the visual indicator of where they are if the custom cursor only follows `mousemove`. Pairing `focusin` events with cursor repositioning ensures the visual "soul" of the UI follows the user regardless of input method.
**Action:** Always add `focusin`/`focusout` listeners to custom cursor logic to move the cursor to the center of the focused element.
