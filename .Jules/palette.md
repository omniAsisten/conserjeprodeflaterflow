## 2025-05-01 - Keyboard Focus for Custom Cursors
**Learning:** When using a custom cursor (`cursor: none`), keyboard focus indicators are critical because the visual pointer is hidden. Syncing the cursor to focus events creates a bridge between mouse and keyboard interaction modes, providing a more cohesive experience.
**Action:** Use a global `focusin` listener to snap the custom cursor to the center of focused elements and apply distinct visual scaling.

## 2025-05-01 - Skip Links with Fixed Navigation
**Learning:** A 'Skip to content' link is essential for keyboard accessibility, especially when the UI has fixed navigation elements. To ensure it works correctly across all browsers, the target container (e.g., `<main id="content">`) should have `tabindex="-1"` and `class="outline-none"` to be programmatically focusable without a visual ring.
**Action:** Always implement a high-contrast skip link as the first focusable element in the `<body>` and ensure the target is properly configured.

## 2025-05-01 - Global Focus Styles in Tailwind CDN
**Learning:** In single-file projects using Tailwind via CDN, defining global focus-visible styles in a `<style>` block is more efficient than duplicating utility classes on every element. Using standard CSS properties like `box-shadow` ensures consistency with the design system without bloating the HTML.
**Action:** Define a global `:focus-visible` style with a themed `box-shadow` in the header's `<style>` tag.
