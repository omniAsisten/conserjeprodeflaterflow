## 2025-06-16 - Enhanced keyboard accessibility and cursor feedback
**Learning:** Custom cursors often break the mental model for keyboard-only users if they don't respond to focus events. Syncing the cursor to the center of focused elements provides a unified experience across input modes.
**Action:** Always include 'focusin' and 'focusout' listeners when implementing custom cursors to ensure they 'snap' to interactive elements during keyboard navigation.
