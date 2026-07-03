## 2025-05-14 - [Accessibility: Bridging Custom Cursors and Keyboard Focus]
**Learning:** When using a custom cursor (`cursor: none`), keyboard focus indicators are often lost or disconnected. Syncing the cursor to focus events via 'focusin' creates a vital bridge between mouse and keyboard interaction modes, ensuring keyboard users have a visual pointer.
**Action:** Implement `focusin` and `focusout` listeners that update the custom cursor's position and visual state (scale, background) based on the focused element's bounding box.

## 2025-05-14 - [Accessibility: Skip Links in Spanish]
**Learning:** For Spanish-language sites, the standard 'Skip to content' link text is 'Saltar al contenido'. The target container (e.g., #content) requires `tabindex="-1"` and `outline-none` to correctly manage focus and prevent unintended focus rings around large containers when the link is activated.
**Action:** Add the skip link as the first focusable element in `<body>` and ensure the target element is properly configured with `tabindex="-1"`.

## 2025-05-14 - [UX: Semantic Refactoring for Interaction]
**Learning:** Converting non-semantic interactive elements (like a `span` with `cursor-pointer`) to semantic tags (like `<button type="button">`) is essential for accessibility. Using `focus-visible` styles ensures high visibility for keyboard users without adding visual noise for mouse users.
**Action:** Use Tailwind's `focus-visible:ring-2` and `focus:outline-none` utilities when converting elements to maintain a clean yet accessible design.
