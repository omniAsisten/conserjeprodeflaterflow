## 2025-05-15 - Synchronized Keyboard Focus for Custom Cursors
**Learning:** When using `cursor: none` for a custom cursor, it is essential to synchronize the visual cursor with keyboard focus using `focusin` events. Otherwise, keyboard users lose visual feedback of their position, which is a major accessibility regression. Additionally, ensuring focus rings wrap tightly around content (using `w-fit`) prevents the "floating ring" effect on wide containers.
**Action:** Always pair mouse movement logic with focusin/focusout listeners to ensure the visual cursor tracks keyboard focus.
