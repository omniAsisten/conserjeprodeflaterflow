## 2025-05-24 - Cursor Focus Sync
**Learning:** When using a custom cursor (`cursor: none`), keyboard focus state is often visually disconnected. Syncing the custom cursor's position to the focused element's center via `focusin` events provides essential visual continuity and confirms the focused state for users.
**Action:** Always implement `focusin`/`focusout` listeners to move custom cursor elements to the center of semantic interactive elements (buttons, links).
