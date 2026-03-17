## 2025-05-15 - [Accessible Skip-Link & Custom Cursor Sync]
**Learning:** Custom 'cursor: none' experiences can leave keyboard users feeling disconnected. Syncing the visual cursor to focus events provides the same level of micro-interaction delight to all users. Additionally, 'sr-only' elements like skip-links require high-contrast focus states to be effective.
**Action:** When implementing custom cursors, always add `focusin` listeners to move the visual cursor to the focused element's center. For skip-links, use high-contrast neon backgrounds that match the app's aesthetic.
