## 2026-04-22 - [Keyboard-Aware Custom Cursor]
**Learning:** Custom cursors that use `cursor: none` on the body can completely disenfranchise keyboard users if they don't visually respond to focus events. In a high-end "2025" design, the cursor should be an inclusive part of the experience, not just a mouse follower.
**Action:** Always implement `focusin` listeners to "snap" custom cursors to focused elements, ensuring the delightful interaction is accessible to everyone.
