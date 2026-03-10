## 2025-05-22 - Accessibility and Keyboard Navigation enhancements

**Learning:** When using a custom cursor (cursor: none), keyboard focus indicators are critical. The visual cursor should track keyboard focus (centering on the focused element) to maintain consistency for keyboard users and provide the same "delight" as mouse users.

**Action:**
- Apply `focus-visible` rings to all interactive elements matching their border radius (`rounded-full` for nav, `rounded-xl` for buttons).
- Use a `focusin` listener to update custom cursor position (`mouseX`, `mouseY`) to the center of the focused element using `getBoundingClientRect()`.
- Add a "Skip to content" (`Saltar al contenido`) link and pair it with `tabindex="-1"` on the target container (`main#content`).
- Ensure all decorative Lucide icons (`<i>` or `<svg>`) have `aria-hidden="true"`.
