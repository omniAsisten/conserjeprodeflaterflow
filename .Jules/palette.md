## 2026-07-01 - Keyboard-Friendly Custom Cursors
**Learning:** Custom cursors that only follow the mouse can make the interface feel disconnected for keyboard users. By syncing the cursor position to focused elements via \`focusin\`, we create a unified interaction model that bridges mouse and keyboard usage.
**Action:** Always include \`focusin\` and \`focusout\` listeners when implementing custom cursors to ensure they "snap" to interactive elements during keyboard navigation.
