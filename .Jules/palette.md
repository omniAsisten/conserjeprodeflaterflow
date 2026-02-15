## 2026-02-15 - Synchronizing Custom Cursors with Keyboard Focus

**Learning:** When using a custom cursor (`cursor: none`), keyboard navigation becomes visually disconnected because the custom cursor remains at the last mouse position while focus moves elsewhere. Supplementing focus rings by moving the custom cursor to the focused element's center via `getBoundingClientRect()` maintains visual continuity and delight for keyboard users.

**Action:** Always pair custom cursor mouse movement logic with `focusin`/`focusout` listeners to track keyboard focus.

## 2026-02-15 - Accessibility for Lucide Icons

**Learning:** Lucide icons initialized via `<i>` tags are replaced by `<svg>` tags at runtime. Applying `aria-hidden="true"` to the initial `<i>` tag is a reliable way to ensure the resulting `<svg>` is ignored by screen readers, as the attribute is preserved during the transformation.

**Action:** Apply `aria-hidden="true"` to decorative `<i>` tags with `data-lucide` to ensure consistent accessibility across the icon lifecycle.
