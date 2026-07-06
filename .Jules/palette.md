## 2026-07-06 - [Accessible Custom Cursors]
**Learning:** Using 'cursor: none' for custom cursor effects completely hides the visual interaction point for keyboard users; this must be mitigated by snapping the cursor to focused elements via 'focusin' event listeners to maintain accessibility.
**Action:** Always implement focus-snapping logic when using custom cursors to ensure keyboard users have a clear visual indicator of their focus position that matches the custom design.
